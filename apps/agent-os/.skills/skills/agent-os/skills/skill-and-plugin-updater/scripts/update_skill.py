#!/usr/bin/env python3
"""
Automated skill update script — fetch, de-Codex, validate, log, and reindex.

Usage:
    update_skill.py <skill-name> --source github --repo owner/repo [--path path] [--ref branch]
    update_skill.py <skill-name> --source url --url https://example.com/skill.tar.gz
    update_skill.py <skill-name> --source local --path .system/my-skill
    update_skill.py <skill-name> --source cloud --remote remote:bucket/skills/my-skill
    update_skill.py <skill-name> --source kimi --url https://kimi.example.com/export/skill

All sources ultimately call the same post-update hook:
    1. Run de-Codex sweep (grep for Codex references)
    2. Run quick_validate.py
    3. Append to CHANGELOG.md
    4. Call reindex_skill.py

Examples:
    update_skill.py notion-research --source github --repo myorg/skills --path skills/notion-research --ref main
    update_skill.py pdf-editor --source url --url https://example.com/pdf-editor.tar.gz
"""

import argparse
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

# ── Path helpers ──────────────────────────────────────────────────────────────

SCRIPT_DIR = Path(__file__).resolve().parent
_REINDEX = SCRIPT_DIR / "reindex_skill.py"
_VALIDATE = SCRIPT_DIR / "quick_validate.py"
_CHANGELOG = SCRIPT_DIR / "changelog_utils.py"
SKILLS_DIR = Path(".skills/skills")
CHANGELOG_ROOT = Path(".readme/changelog.readme.md") if Path(".readme/changelog.readme.md").exists() else Path("CHANGELOG.md")


def _load_changelog_utils():
    spec = importlib.util.spec_from_file_location("changelog_utils", str(_CHANGELOG))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ── Source fetchers ───────────────────────────────────────────────────────────

def _fetch_github(owner: str, repo: str, path: str, ref: str, tmp: str) -> Path:
    """Shallow-clone and sparse-checkout the skill subdirectory."""
    clone_dir = os.path.join(tmp, "repo")
    subprocess.run(
        ["git", "clone", "--filter=blob:none", "--depth=1", "--sparse",
         "--single-branch", "--branch", ref,
         f"https://github.com/{owner}/{repo}.git", clone_dir],
        check=True,
    )
    subprocess.run(["git", "sparse-checkout", "set", path], cwd=clone_dir, check=True)
    extracted = os.path.join(clone_dir, path)
    if not os.path.exists(extracted):
        raise FileNotFoundError(f"Path '{path}' not found in repo at ref '{ref}'")
    return Path(extracted)


def _fetch_url(url: str, tmp: str) -> Path:
    """Download and extract an archive (tar.gz, tar.bz2, zip) to tmp."""
    dest = os.path.join(tmp, "download")
    os.makedirs(dest)
    try:
        urllib.request.urlretrieve(url, os.path.join(dest, "archive"))
    except Exception as exc:
        raise RuntimeError(f"URL fetch failed: {exc}") from exc

    archive = os.path.join(dest, "archive")
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive, "r") as z:
            z.extractall(dest)
    else:
        with tarfile.open(archive, "r:*") as t:
            t.extractall(dest, filter="data")

    # Find the actual skill directory (top-level folder with SKILL.md)
    for item in os.listdir(dest):
        if item in ("archive", "download"):
            continue
        full = os.path.join(dest, item)
        if os.path.isdir(full) and os.path.exists(os.path.join(full, "SKILL.md")):
            return Path(full)
    raise FileNotFoundError(f"No SKILL.md found after extracting {url}")


def _fetch_local(source_path: str, tmp: str) -> Path:
    src = Path(source_path).resolve()
    if not src.exists():
        raise FileNotFoundError(f"Local path does not exist: {source_path}")
    skill_md = src / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"SKILL.md not found in: {source_path}")
    return src


def _fetch_cloud(remote_path: str, tmp: str) -> Path:
    """Use rclone to fetch from S3/GCS/Azure/etc."""
    dest = os.path.join(tmp, "cloud-skill")
    os.makedirs(dest, exist_ok=True)
    result = subprocess.run(
        ["rclone", "copy", remote_path, dest],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"rclone failed: {result.stderr}")
    # Find SKILL.md
    for root, dirs, files in os.walk(dest):
        if "SKILL.md" in files:
            return Path(root)
    raise FileNotFoundError(f"SKILL.md not found after rclone copy from {remote_path}")


def _fetch_kimi(export_url: str, tmp: str) -> Path:
    """Download a Kimi .skill bundle and extract it."""
    bundle = os.path.join(tmp, "kimi.skill")
    urllib.request.urlretrieve(export_url, bundle)
    dest = os.path.join(tmp, "kimi-extracted")
    os.makedirs(dest)
    with zipfile.ZipFile(bundle, "r") as z:
        z.extractall(dest)
    for item in os.listdir(dest):
        full = os.path.join(dest, item)
        if os.path.isdir(full) and os.path.exists(os.path.join(full, "SKILL.md")):
            return Path(full)
    raise FileNotFoundError("No SKILL.md found in Kimi bundle")


# ── De-Codex ──────────────────────────────────────────────────────────────────

CODEX_PATTERNS = [
    re.compile(r"codex mcp add", re.IGNORECASE),
    re.compile(r"\$CODEX_HOME", re.IGNORECASE),
    re.compile(r"~/.codex/skills", re.IGNORECASE),
    re.compile(r"codex --enable rmcp_client", re.IGNORECASE),
    re.compile(r"Restart Codex", re.IGNORECASE),
]

REPLACEMENTS = [
    ("codex mcp add <name>", "[MCP] Add this skill's MCP server to your AI tool's config"),
    ("$CODEX_HOME", ".skills/skills/"),
    ("~/.codex/skills/", ".skills/skills/"),
    ("codex --enable rmcp_client", "[MCP] Enable the MCP client in your AI tool"),
    ("Restart Codex", "Restart your AI tool"),
]


def _decodex_skill(skill_dir: Path) -> list[str]:
    """Scan and fix Codex-specific references in a skill folder. Returns list of fixes."""
    fixes = []
    for file_path in skill_dir.rglob("*"):
        if file_path.is_dir():
            continue
        if file_path.suffix in (".py", ".sh", ".md", ".yaml", ".yml", ".txt"):
            try:
                text = file_path.read_text(encoding="utf-8")
            except Exception:
                continue
            original = text
            for pattern in CODEX_PATTERNS:
                if pattern.search(text):
                    fixes.append(f"  {file_path.relative_to(skill_dir)}: {pattern.pattern}")
            for old, new in REPLACEMENTS:
                text = text.replace(old, new)
            if text != original:
                file_path.write_text(text, encoding="utf-8")
                fixes.append(f"  [REPLACED] {file_path.relative_to(skill_dir)}")
    return fixes


# ── Post-update hook ──────────────────────────────────────────────────────────

def _post_update(skill_name: str, skill_dir: Path, source_label: str):
    """Validate, log to CHANGELOG, and reindex a skill after update."""

    # 1. De-Codex sweep
    fixes = _decodex_skill(skill_dir)
    if fixes:
        print(f"[De-Codex] {len(fixes)} reference(s) replaced:")
        for f in fixes:
            print(f)
    else:
        print("[De-Codex] No Codex references found")

    # 2. Validate
    if _VALIDATE.exists():
        result = subprocess.run([sys.executable, str(_VALIDATE), str(skill_dir)],
                               capture_output=True, text=True)
        if result.returncode == 0:
            print(f"[OK] quick_validate passed for '{skill_name}'")
        else:
            print(f"[WARN] quick_validate issues:\n{result.stdout}")
    else:
        print("[WARN] quick_validate.py not found — skipping validation")

    # 3. CHANGELOG
    try:
        cl = _load_changelog_utils()
        cl.append_changelog_entry(
            skill_name=skill_name,
            change_type="Updated",
            description=f"Updated from source",
            source=source_label,
        )
    except Exception as e:
        print(f"[WARN] Could not update CHANGELOG: {e}")

    # 4. Reindex
    if _REINDEX.exists():
        result = subprocess.run(
            [sys.executable, str(_REINDEX), str(skill_dir)],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0:
            print(f"[OK] skill-finder index updated for '{skill_name}'")
        else:
            print(f"[WARN] reindex returned {result.returncode}: {result.stderr.strip()}")
    else:
        print("[WARN] reindex_skill.py not found — skipping index update")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Update a skill from a specified source.")
    parser.add_argument("skill_name", help="Name of the skill to update (must already exist)")
    parser.add_argument("--source", choices=["github", "url", "local", "cloud", "kimi"],
                        required=True, help="Source type")
    parser.add_argument("--repo", help="owner/repo (github only)")
    parser.add_argument("--path", help="Path to skill inside repo or local folder")
    parser.add_argument("--ref", default="main", help="Git branch/tag (github only)")
    parser.add_argument("--url", help="URL to archive or Kimi export (url/kimi)")
    parser.add_argument("--remote", help="rclone remote:path (cloud)")
    parser.add_argument("--force", action="store_true",
                        help="Replace even if source has no newer SKILL.md")

    args = parser.parse_args()

    skill_dir = SKILLS_DIR / args.skill_name
    if not skill_dir.exists():
        plugins_dir = Path(".skills/plugins") / args.skill_name
        if plugins_dir.exists():
            skill_dir = plugins_dir
        else:
            print(f"[ERROR] Skill or plugin '{args.skill_name}' does not exist in .skills/skills or .skills/plugins")
            print("        Use skill-and-plugin-creator to create it, or skill-and-plugin-installer to install it.")
            sys.exit(1)

    tmp = tempfile.mkdtemp(prefix="skill-update-")
    try:
        # ── Fetch ──────────────────────────────────────────────────
        if args.source == "github":
            if not args.repo or not args.path:
                print("[ERROR] --repo and --path are required for github source")
                sys.exit(1)
            owner, repo = args.repo.split("/", 1)
            fetched = _fetch_github(owner, repo, args.path, args.ref, tmp)
            source_label = f"github:{owner}/{repo}@{args.ref}"

        elif args.source == "url":
            if not args.url:
                print("[ERROR] --url is required for url source")
                sys.exit(1)
            fetched = _fetch_url(args.url, tmp)
            source_label = f"url:{args.url}"

        elif args.source == "local":
            if not args.path:
                print("[ERROR] --path is required for local source")
                sys.exit(1)
            fetched = _fetch_local(args.path, tmp)
            source_label = f"local:{args.path}"

        elif args.source == "cloud":
            if not args.remote:
                print("[ERROR] --remote is required for cloud source")
                sys.exit(1)
            fetched = _fetch_cloud(args.remote, tmp)
            source_label = f"cloud:{args.remote}"

        elif args.source == "kimi":
            if not args.url:
                print("[ERROR] --url is required for kimi source")
                sys.exit(1)
            fetched = _fetch_kimi(args.url, tmp)
            source_label = f"kimi:{args.url}"

        print(f"[OK] Fetched skill from {args.source} → {fetched}")

        # ── Deploy (replace skill folder contents) ─────────────────
        for item in os.listdir(fetched):
            src_item = os.path.join(fetched, item)
            dst_item = skill_dir / item
            if dst_item.exists():
                if dst_item.is_dir():
                    shutil.rmtree(dst_item)
                else:
                    os.remove(dst_item)
            if os.path.isdir(src_item):
                shutil.copytree(src_item, dst_item)
            else:
                shutil.copy2(src_item, dst_item)

        print(f"[OK] Deployed update to {skill_dir}")

        # ── Post-update: validate + de-Codex + CHANGELOG + reindex ─
        _post_update(args.skill_name, skill_dir, source_label)

        print(f"\n[OK] Skill '{args.skill_name}' updated successfully from {args.source}")
        sys.exit(0)

    except Exception as exc:
        print(f"[ERROR] {exc}")
        sys.exit(1)
    finally:
        if os.path.isdir(tmp):
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()

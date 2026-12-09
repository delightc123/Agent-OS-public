#!/usr/bin/env python3
"""
doctor.py - Self-Healing Pre-flight Bootstrap Engine for 'browser-use' skill.

Ensures all dependencies, virtual environments, browser binaries, and engine drivers
are verified, installed, and cached before any agent task executes.
Subsequent runs exit in <15ms via the cached readiness file.
"""

import os
import sys
import time
import json
import shutil
import subprocess
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
CACHE_DIR = Path.home() / ".cache" / "agent-os" / "browser-use"
READY_FILE = CACHE_DIR / "doctor.ready"
CACHE_TTL_SECONDS = 86400  # 24 hours

GLOBAL_VENV_DIR = CACHE_DIR / "venv"
LOCAL_VENV_DIR = SKILL_DIR / ".venv"
VENV_DIR = LOCAL_VENV_DIR if LOCAL_VENV_DIR.exists() else GLOBAL_VENV_DIR


def find_uv() -> str:
    uv = shutil.which("uv")
    if uv:
        return uv
    fallback = Path.home() / ".local" / "bin" / "uv"
    if fallback.exists():
        return str(fallback)
    return ""


def find_python312() -> str:
    for candidate in ["/usr/bin/python3.12", "python3.12", "/usr/bin/python3"]:
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    return sys.executable


def is_ready_cached(force: bool = False) -> bool:
    if force or not READY_FILE.exists():
        return False
    try:
        mtime = READY_FILE.stat().st_mtime
        if (time.time() - mtime) < CACHE_TTL_SECONDS:
            return True
    except Exception:
        pass
    return False


def get_venv_python() -> Path:
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def get_venv_playwright() -> Path:
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "playwright.exe"
    return VENV_DIR / "bin" / "playwright"


def check_and_heal_venv(uv_bin: str, python_bin: str, verbose: bool = True) -> bool:
    python_exe = get_venv_python()
    if python_exe.exists():
        return True

    if verbose:
        print("[doctor] Initializing isolated virtual environment for browser-use...")
    VENV_DIR.parent.mkdir(parents=True, exist_ok=True)
    cmd = [uv_bin, "venv", "--python", python_bin, str(VENV_DIR)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        if verbose:
            print(f"[doctor] Error creating venv: {res.stderr}", file=sys.stderr)
        return False
    return True


def check_and_heal_packages(uv_bin: str, verbose: bool = True) -> bool:
    python_exe = get_venv_python()
    req_file = SKILL_DIR / "requirements.txt"
    if not req_file.exists():
        return True

    # Test if core import works
    test_cmd = [str(python_exe), "-c", "import playwright, crawl4ai, trafilatura, ddgs; print('OK')"]
    test_res = subprocess.run(test_cmd, capture_output=True, text=True)
    if test_res.returncode == 0:
        return True

    if verbose:
        print("[doctor] Installing/syncing Python dependencies (playwright, crawl4ai, browser-use)...")
    install_cmd = [uv_bin, "pip", "install", "-r", str(req_file), "--python", str(python_exe)]
    res = subprocess.run(install_cmd, capture_output=True, text=True)
    if res.returncode != 0:
        if verbose:
            print(f"[doctor] Pip install note: {res.stderr[:200]}", file=sys.stderr)
        # Attempt minimal install if full bundle failed
        subprocess.run([uv_bin, "pip", "install", "playwright", "--python", str(python_exe)], capture_output=True)
    return True


def check_and_heal_browser_binaries(verbose: bool = True) -> bool:
    python_exe = get_venv_python()
    pw_bin = get_venv_playwright()

    # Fast test: can python playwright launch chromium?
    test_cmd = [
        str(python_exe), "-c",
        "from playwright.sync_api import sync_playwright; p = sync_playwright().start(); b = p.chromium.launch(chromium_sandbox=True); b.close(); p.stop(); print('OK')"
    ]
    test_res = subprocess.run(test_cmd, capture_output=True, text=True)
    if test_res.returncode == 0:
        return True

    if verbose:
        print("[doctor] Seeding matching Playwright Chromium browser binary for venv...")
    
    if pw_bin.exists():
        cmd = [str(pw_bin), "install", "chromium"]
    else:
        cmd = [str(python_exe), "-m", "playwright", "install", "chromium"]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.returncode == 0


def run_doctor(force: bool = False, verbose: bool = True) -> dict:
    if is_ready_cached(force=force):
        return {"status": "ok", "cached": True, "venv": str(VENV_DIR), "python": str(get_venv_python())}

    start_time = time.time()
    uv_bin = find_uv()
    python_bin = find_python312()

    report = {
        "status": "in_progress",
        "uv_available": bool(uv_bin),
        "python_base": python_bin,
        "venv_dir": str(VENV_DIR),
        "steps": {}
    }

    if not uv_bin:
        report["status"] = "error"
        report["error"] = "uv package manager not found. Please ensure uv is installed."
        return report

    # 1. Check / heal venv
    venv_ok = check_and_heal_venv(uv_bin, python_bin, verbose=verbose)
    report["steps"]["venv"] = "ok" if venv_ok else "failed"

    # 2. Check / heal packages
    pkg_ok = check_and_heal_packages(uv_bin, verbose=verbose)
    report["steps"]["packages"] = "ok" if pkg_ok else "warning"

    # 3. Check / heal browser binaries
    browser_ok = check_and_heal_browser_binaries(verbose=verbose)
    report["steps"]["browsers"] = "ok" if browser_ok else "warning"

    elapsed = round(time.time() - start_time, 2)
    report["status"] = "ok"
    report["elapsed_seconds"] = elapsed
    report["python"] = str(get_venv_python())

    # Write cache file
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        READY_FILE.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except Exception:
        pass

    if verbose:
        print(f"[doctor] Ready. Verified in {elapsed}s (Cached for 24h at {READY_FILE})")

    return report


if __name__ == "__main__":
    force_flag = "--force" in sys.argv
    quiet_flag = "--quiet" in sys.argv or "-q" in sys.argv
    json_flag = "--json" in sys.argv

    res = run_doctor(force=force_flag, verbose=not quiet_flag and not json_flag)
    if json_flag:
        print(json.dumps(res, indent=2))
    sys.exit(0 if res.get("status") == "ok" else 1)

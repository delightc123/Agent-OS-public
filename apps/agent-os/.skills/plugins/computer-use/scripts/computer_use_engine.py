#!/usr/bin/env python3
"""
computer_use_engine: Python Code Mode Engine for AI Agent Desktop Automation
Pre-imports high-level primitives for batch desktop automation, CDP, and headless testing.
"""

import os
import sys
import time
import subprocess
import signal
import json
from pathlib import Path

STATE_DIR = Path(os.environ.get("XDG_RUNTIME_DIR") or Path.home() / ".cache") / "agent-os" / "computer-use"
STATE_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
if STATE_DIR.is_symlink() or STATE_DIR.stat().st_uid != os.getuid():
    raise RuntimeError("Computer Use state directory must be owned by the current user.")

DEFAULT_DISPLAY = ":99"
AGENT_BROWSER_BIN = os.environ.get("AGENT_BROWSER_BIN", "agent-browser")


class ScreenManager:
    def __init__(self, display=DEFAULT_DISPLAY, resolution="1920x1080x24"):
        self.display = display
        self.resolution = resolution
        self.disp_num = self.display.lstrip(":")

    def start(self, display=None, resolution=None):
        disp = display or self.display
        res = resolution or self.resolution
        num = disp.lstrip(":")
        pid_file = STATE_DIR / f"xvfb_{num}.pid"

        if pid_file.exists():
            try:
                pid = int(pid_file.read_text().strip())
                os.kill(pid, 0)
                print(f"[Screen] Virtual display :{num} is already running (PID: {pid}).")
                return True
            except OSError:
                pid_file.unlink(missing_ok=True)

        print(f"[Screen] Starting virtual display :{num} ({res})...")
        proc = subprocess.Popen(
            ["Xvfb", f":{num}", "-screen", "0", res, "-nolisten", "tcp", "+extension", "GLX", "+render", "-noreset"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        pid_file.write_text(str(proc.pid))

        # Wait for display readiness
        for _ in range(30):
            time.sleep(0.1)
            res_code = subprocess.run(
                ["xset", "q"],
                env={**os.environ, "DISPLAY": f":{num}"},
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            ).returncode
            if res_code == 0:
                print(f"[Screen] Virtual display :{num} ready (PID: {proc.pid}).")
                return True

        print(f"[Screen] Error: Virtual display :{num} timed out starting.")
        return False

    def stop(self, display=None):
        disp = display or self.display
        num = disp.lstrip(":")
        pid_file = STATE_DIR / f"xvfb_{num}.pid"
        if pid_file.exists():
            try:
                pid = int(pid_file.read_text().strip())
                os.kill(pid, signal.SIGTERM)
                time.sleep(0.2)
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
            except OSError:
                pass
            pid_file.unlink(missing_ok=True)
            print(f"[Screen] Virtual display :{num} stopped.")
        else:
            print(f"[Screen] No running display :{num} found.")

    def status(self):
        displays = []
        for p in STATE_DIR.glob("xvfb_*.pid"):
            num = p.stem.replace("xvfb_", "")
            try:
                pid = int(p.read_text().strip())
                os.kill(pid, 0)
                displays.append(f":{num} (PID: {pid})")
            except OSError:
                p.unlink(missing_ok=True)
        return displays


class Recorder:
    def __init__(self, display=DEFAULT_DISPLAY):
        self.display = display
        self.pid_file = STATE_DIR / "record.pid"
        self.target_file = STATE_DIR / "record.target"

    def start(self, output_path="/tmp/screen_recording.mp4", display=None):
        disp = display or self.display
        num = disp.lstrip(":")
        out = Path(output_path).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)

        if self.pid_file.exists():
            try:
                pid = int(self.pid_file.read_text().strip())
                os.kill(pid, 0)
                print(f"[Record] Recording already active (PID: {pid}). Stop it first.")
                return False
            except OSError:
                self.pid_file.unlink(missing_ok=True)

        # Detect encoder
        encoder_args = ["-c:v", "libopenh264", "-pix_fmt", "yuv420p"]
        try:
            enc_out = subprocess.check_output(["ffmpeg", "-encoders"], stderr=subprocess.DEVNULL, text=True)
            if "libx264" in enc_out:
                encoder_args = ["-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p"]
            elif out.suffix == ".webm":
                encoder_args = ["-c:v", "libvpx", "-b:v", "1M", "-pix_fmt", "yuv420p"]
            elif out.suffix == ".gif":
                encoder_args = ["-c:v", "gif"]
        except Exception:
            pass

        cmd = [
            "ffmpeg", "-y", "-f", "x11grab", "-draw_mouse", "1",
            "-video_size", "1920x1080", "-i", f":{num}.0",
            *encoder_args, str(out)
        ]

        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.pid_file.write_text(str(proc.pid))
        self.target_file.write_text(str(out))
        print(f"[Record] Started screen recording on {disp} -> {out} (PID: {proc.pid})")
        return True

    def stop(self):
        if not self.pid_file.exists():
            print("[Record] No active recording found.")
            return None
        try:
            pid = int(self.pid_file.read_text().strip())
            os.kill(pid, signal.SIGINT)
            time.sleep(1)
            try:
                os.kill(pid, signal.SIGKILL)
            except OSError:
                pass
        except OSError:
            pass
        self.pid_file.unlink(missing_ok=True)

        target = "recording"
        if self.target_file.exists():
            target = self.target_file.read_text().strip()
            self.target_file.unlink(missing_ok=True)

        size_str = ""
        if Path(target).exists():
            size_mb = Path(target).stat().st_size / 1024
            size_str = f" ({size_mb:.1f} KB)"
        print(f"[Record] Screen recording saved to: {target}{size_str}")
        return target


# --- Primitives for Code Mode ---

screen = ScreenManager()
record = Recorder()

def launch(cmd, display=DEFAULT_DISPLAY, wait=0.5):
    """Launch any app inside display (default :99)."""
    disp = display or DEFAULT_DISPLAY
    num = disp.lstrip(":")
    pid_file = STATE_DIR / f"xvfb_{num}.pid"
    if not pid_file.exists():
        screen.start(disp)

    env = os.environ.copy()
    env["DISPLAY"] = disp
    env["QT_QPA_PLATFORM"] = "xcb"
    env["GDK_BACKEND"] = "x11"

    if isinstance(cmd, str):
        import shlex
        args = shlex.split(cmd)
    else:
        args = list(cmd)

    proc = subprocess.Popen(args, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    (STATE_DIR / "last_app.pid").write_text(str(proc.pid))
    print(f"[App] Launched: {args[0]} (PID: {proc.pid}) on {disp}")
    if wait > 0:
        time.sleep(wait)
    return proc

def click(x, y, display=DEFAULT_DISPLAY, button=1):
    """Click mouse at coordinates."""
    cmd = ["xdotool", "mousemove", str(x), str(y), "click", str(button)]
    subprocess.run(cmd, env={**os.environ, "DISPLAY": display}, check=True)

def dblclick(x, y, display=DEFAULT_DISPLAY):
    """Double-click mouse at coordinates."""
    cmd = ["xdotool", "mousemove", str(x), str(y), "click", "--repeat", "2", "1"]
    subprocess.run(cmd, env={**os.environ, "DISPLAY": display}, check=True)

def rclick(x, y, display=DEFAULT_DISPLAY):
    """Right-click mouse at coordinates."""
    click(x, y, display=display, button=3)

def type_text(text, display=DEFAULT_DISPLAY, delay_ms=12):
    """Type string into active window."""
    cmd = ["xdotool", "type", "--delay", str(delay_ms), text]
    subprocess.run(cmd, env={**os.environ, "DISPLAY": display}, check=True)

def press_key(key, display=DEFAULT_DISPLAY):
    """Send key press (e.g. 'Return', 'Escape', 'BackSpace')."""
    cmd = ["xdotool", "key", key]
    subprocess.run(cmd, env={**os.environ, "DISPLAY": display}, check=True)

def hotkey(*keys, display=DEFAULT_DISPLAY):
    """Send key combinations (e.g. hotkey('ctrl', 's'))."""
    combo = "+".join(keys)
    press_key(combo, display=display)

def screenshot(output_path=None, display=DEFAULT_DISPLAY):
    """Capture screenshot of the virtual display."""
    if not output_path:
        output_path = str(STATE_DIR / f"shot_{int(time.time())}.png")
    out = Path(output_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    # Try scrot, fallback to import
    res = subprocess.run(
        ["scrot", "-z", str(out)],
        env={**os.environ, "DISPLAY": display},
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    if res.returncode != 0:
        subprocess.run(
            ["import", "-window", "root", str(out)],
            env={**os.environ, "DISPLAY": display},
            check=True
        )

    if out.exists():
        kb = out.stat().st_size / 1024
        print(f"[Screenshot] Saved: {out} ({kb:.1f} KB)")
        return str(out)
    raise RuntimeError("Screenshot capture failed")


# --- CDP / Protocol Layer Helpers ---

class CDPController:
    def __init__(self, bin_path=AGENT_BROWSER_BIN):
        self.bin = bin_path

    def _exec(self, *args, port=None):
        cmd = [self.bin]
        if port:
            cmd.extend(["--cdp", str(port)])
        cmd.extend(args)
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"agent-browser error: {res.stderr.strip() or res.stdout.strip()}")
        return res.stdout.strip()

    def connect(self, port=9222):
        return self._exec("connect", str(port))

    def snapshot(self, port=None, interactive_only=True):
        args = ["snapshot"]
        if interactive_only:
            args.append("-i")
        return self._exec(*args, port=port)

    def click(self, ref_or_selector, port=None):
        return self._exec("click", ref_or_selector, port=port)

    def fill(self, ref, text, port=None):
        return self._exec("fill", ref, text, port=port)

    def screenshot(self, output_path=None, port=None, annotate=True):
        if not output_path:
            output_path = str(STATE_DIR / f"cdp_shot_{int(time.time())}.png")
        args = ["screenshot"]
        if annotate:
            args.append("--annotate")
        args.append(output_path)
        self._exec(*args, port=port)
        return output_path

    def errors(self, port=None):
        return self._exec("errors", port=port)

    def console(self, port=None):
        return self._exec("console", port=port)

    def close(self):
        try:
            self._exec("close", "--all")
        except Exception:
            pass

cdp = CDPController()


def run_code_mode(code_str):
    """Executes code_str in an environment with all pre-imported helpers."""
    ctx = {
        "screen": screen,
        "record": record,
        "launch": launch,
        "click": click,
        "dblclick": dblclick,
        "rclick": rclick,
        "type_text": type_text,
        "press_key": press_key,
        "hotkey": hotkey,
        "screenshot": screenshot,
        "cdp": cdp,
        "sleep": time.sleep,
        "time": time,
        "os": os,
        "sys": sys,
        "Path": Path,
        "json": json,
    }
    exec(code_str, ctx)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "-":
        # Read from file
        code = Path(sys.argv[1]).read_text()
    else:
        # Read from stdin
        code = sys.stdin.read()

    if code.strip():
        run_code_mode(code)

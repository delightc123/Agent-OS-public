#!/usr/bin/env python3
"""
Lightweight programmatic execution wrapper.
Executes a command or pipeline, suppresses noisy outputs, enforces timeout,
and returns a structured JSON summary to protect agent context windows.
"""

import argparse
import json
import subprocess
import sys


def run_and_synthesize(command: str, max_lines: int = 25, timeout: int = 60) -> int:
    try:
        proc = subprocess.run(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=timeout,
        )
        lines = [line.rstrip() for line in proc.stdout.splitlines() if line.strip()]
        total_lines = len(lines)
        truncated = total_lines > max_lines
        displayed = lines[:max_lines] if truncated else lines

        payload = {
            "command": command,
            "exit_code": proc.returncode,
            "success": proc.returncode == 0,
            "total_output_lines": total_lines,
            "truncated": truncated,
            "output_preview": displayed,
        }
        print(json.dumps(payload, indent=2))
        return proc.returncode
    except subprocess.TimeoutExpired:
        print(
            json.dumps(
                {
                    "command": command,
                    "error": f"Command timed out after {timeout} seconds",
                    "success": False,
                },
                indent=2,
            )
        )
        return 124
    except Exception as e:
        print(
            json.dumps(
                {"command": command, "error": str(e), "success": False}, indent=2
            )
        )
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run command and emit concise JSON summary."
    )
    parser.add_argument("cmd", help="Shell command to run")
    parser.add_argument(
        "--max-lines",
        type=int,
        default=25,
        help="Max output lines to return to context",
    )
    parser.add_argument(
        "--timeout", type=int, default=60, help="Timeout in seconds"
    )
    args = parser.parse_args()
    sys.exit(run_and_synthesize(args.cmd, args.max_lines, args.timeout))

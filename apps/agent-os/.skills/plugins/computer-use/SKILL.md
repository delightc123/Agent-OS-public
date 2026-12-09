---
name: computer-use
description: "Direct desktop application automation, testing, screen recording, and visual inspection for Linux and cross-platform environments. Controls desktop applications (Electron, Tauri, Qt, GTK, native binaries) with zero interruption to the user's primary display. Features 3 progressive tiers: (1) Protocol/CDP via agent-browser for Electron/web desktop apps with semantic DOM trees, console logs, and worktree isolation; (2) AT-SPI2 D-Bus for native Linux GUI introspection; and (3) Headless Virtual Display (Xvfb) with high-res screenshots (scrot/import), full screen video recording (ffmpeg), and input simulation (xdotool). Make sure to use this skill whenever the user mentions automating desktop apps, testing desktop features, launching desktop apps, taking desktop screenshots, screen recording desktop interactions, or clicking and interacting with apps without interrupting their work."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["computer-use", "agent-browser", "Xvfb", "ffmpeg", "scrot", "xdotool"] },
      },
  }
---

# Computer Use

Direct, ultra-fast desktop automation and testing. Built with a progressive architecture that guarantees **zero disruption** to the user's active monitor, mouse, and keyboard while maximizing the **Linux Advantage**.

Run the bundled launcher at `.skills/plugins/computer-use/scripts/computer-use` from the workspace. Its headless desktop commands use Linux and start on display `:99` by default.

```
┌─────────────────────────────────────────────────────────────┐
│  Tier 0: Linux Terminal & State Sovereignty (Fastest - 2ms) │
│  - Config files: Edit ~/.config/<app>/ directly (no clicks) │
│  - D-Bus & IPC: qdbus / busctl for instant window & app ops │
│  - CLI Discoverability: .desktop files & process trees      │
├─────────────────────────────────────────────────────────────┤
│  Tier 1: Protocol / CDP (Electron, Tauri, Chromium)         │
│  - Connect via --remote-debugging-port                      │
│  - Semantic snapshots (@e1, @e2), console logs, network     │
│  - Multi-agent worktree isolation, zero cursor movement     │
├─────────────────────────────────────────────────────────────┤
│  Tier 2: Linux AT-SPI2 D-Bus (Native Qt / GTK)              │
│  - Direct widget introspection via org.a11y.Bus             │
│  - Deterministic named node clicks (Save, Cancel, Submit)   │
├─────────────────────────────────────────────────────────────┤
│  Tier 3: Headless Virtual Display (Full GUI / Any Binary)   │
│  - Xvfb in RAM (:99), completely decoupled from physical DP │
│  - Instant screenshots (scrot / import)                     │
│  - Headless video recording (ffmpeg)                        │
│  - Input synthesis (xdotool mousemove, click, type, key)   │
└─────────────────────────────────────────────────────────────┘
```

---

## The Linux Advantage: Terminal & System Sovereignty

Unlike closed operating systems (macOS/Windows) where agents are forced into "blind pixel clicking" because the OS is a black box, **Linux gives the agent full terminal and code-level access to the entire desktop stack.**

Agents must follow the **Rule of Linux Primacy**:

### 1. Config & File Sovereignty Over GUI Clicking
If a task requires changing an application preference, theme, keyboard shortcut, or workspace setting:
* **Do NOT:** Launch the app, screenshot, find "Settings", click "Preferences", and click checkboxes.
* **DO:** Directly read or edit the application's configuration file in `~/.config/`, `~/.local/share/`, or pass CLI arguments:
  ```bash
  # Check app configs directly:
  ls ~/.config/<app-name>/
  # Or pass launch-time configuration flags
  ```
GUI clicking should be reserved for **visual testing, user flows, and verifying features that specifically require UI interaction.**

### 2. D-Bus & IPC Orchestration
Linux desktop applications and the KDE Plasma desktop communicate over D-Bus (`qdbus`, `busctl`):
* **Query active windows / KWin:** `qdbus org.kde.KWin /KWin queryWindowInfo`
* **Control media playback (MPRIS):** `qdbus org.mpris.MediaPlayer2.* /org/mpris/MediaPlayer2 PlayPause`
* **Send notifications:** `notify-send "Test Passed" "Desktop feature verified successfully"`
* **Query accessibility nodes:** Query `org.a11y.Bus` to identify widgets without taking screenshots.

### 3. Discovering App Capabilities via `.desktop` Files
When interacting with an installed app, inspect its `.desktop` entry to discover its exact binary name, arguments, and supported modes:
```bash
grep -E "Exec|StartupWMClass" /usr/share/applications/<app>.desktop ~/.local/share/applications/<app>.desktop 2>/dev/null
```

### 4. Toolkit Overrides & Environment Flags
Control the GUI toolkit at launch time using environment variables:
* `QT_QPA_PLATFORM=xcb`: Forces Qt apps to connect cleanly to X11 virtual displays (`:99`).
* `GDK_BACKEND=x11`: Forces GTK apps to render into X11 virtual displays (`:99`).
* `ELECTRON_ENABLE_LOGGING=1`: Dumps internal renderer console errors straight to terminal stdout.
* `QT_ACCESSIBILITY=1`: Forces Qt applications to expose their full widget hierarchy over D-Bus.

---

## Universal Non-Negotiable: Zero Screen Hijacking

Never pull the user's active screen or mouse pointer away.
- **Default to Background:** Always run GUI applications and tests inside the virtual display (`:99`) or over a CDP port.
- **Physical Display Exemption:** Only target the user's active display (`DISPLAY=:0` or native Wayland) if the user explicitly instructs: *"do it on my screen"* or *"click the window I have open"*.

---

## 1. Python Code Mode (1-Turn Batch Execution)

Just like `browser-use`, `computer-use` natively supports **Python Code Mode** via heredocs (`<<'PY'`). Instead of 10 round trips of back-and-forth tool calls, write a single Python script with pre-imported desktop automation primitives:

```bash
computer-use <<'PY'
# 1-Turn Batch Test
screen.start()
record.start("/tmp/test-flow.mp4")

app = launch("kcalc", wait=1.5)

# Python loops & conditional logic
for key in ["8", "plus", "9", "Return"]:
    press_key(key)
    sleep(0.2)

screenshot("/tmp/kcalc_result.png")
record.stop()

# Clean shutdown
screen.stop()
app.terminate()
PY
```

### Pre-Imported Code Mode Primitives:
* **`screen`**: `screen.start([display], [res])`, `screen.stop()`, `screen.status()`
* **`record`**: `record.start(path, [display])`, `record.stop()`
* **`launch(cmd, wait=0.5)`**: Spawns GUI app inside background display `:99` with `QT_QPA_PLATFORM=xcb` & `GDK_BACKEND=x11`. Returns process object.
* **`click(x, y, [button])`**, **`dblclick(x, y)`**, **`rclick(x, y)`**
* **`type_text(text, delay_ms=12)`**
* **`press_key(key)`** (e.g. `Return`, `Tab`, `BackSpace`, `Escape`)
* **`hotkey(*keys)`** (e.g. `hotkey('ctrl', 's')`)
* **`screenshot(path)`**: Captures high-res PNG from virtual display.
* **`cdp`**: `cdp.connect(port)`, `cdp.snapshot()`, `cdp.click(ref)`, `cdp.fill(ref, text)`, `cdp.screenshot(path)`, `cdp.errors()`, `cdp.console()`.
* **Standard libraries**: `time.sleep`, `Path`, `json`, `os`, `sys`.

---

## 2. CLI Mode (Individual Commands & Chaining)

For quick single actions or shell scripts:

### Launching an App
```bash
# Launch an app inside the isolated virtual display :99
computer-use launch kcalc
computer-use launch dolphin
computer-use launch gimp
```
*(The command automatically starts the virtual display server if it isn't already running).*

### Taking Screenshots
```bash
# Capture full virtual display state
computer-use screenshot /tmp/desktop-state.png
```

### Screen Recording (Video / GIF)
Record full video footage of automated interactions to provide visual proof of walkthroughs or debugging:
```bash
# Start background recording
computer-use record start /tmp/test-run.mp4

# Perform actions (clicks, typing, shortcuts)
computer-use click 150 220
computer-use type "Hello World"
computer-use key Return

# Stop recording and finalize video
computer-use record stop
```

### Input Simulation
```bash
# Left click at coordinates
computer-use click 400 300

# Double click
computer-use dblclick 400 300

# Right click (context menu)
computer-use rclick 400 300

# Type text (with natural character pacing)
computer-use type "Search query"

# Press keyboard shortcuts
computer-use key "ctrl+s"
computer-use key Return
computer-use key Tab
```

### Managing Virtual Displays
```bash
computer-use screen status       # Check active virtual displays and recordings
computer-use screen stop         # Stop :99 and cleanup memory buffers
```

---

## 2. Electron & Chromium Desktop Apps (Tier 1 - CDP)

For apps built on Electron (VS Code, Slack, Obsidian, Spotify, Discord, Figma, or any custom Electron/Tauri app being developed), use **Protocol / CDP** via `computer-use cdp` or `agent-browser`.

### Core Workflow (Jacob's Worktree Isolation)
Each agent in its own Git worktree launches its own dev server or app with an explicit debugging port:

```bash
# 1. Launch with remote debugging enabled
my-electron-app --remote-debugging-port=9222 &
# or for an existing installed app:
obsidian --remote-debugging-port=9222 &

# 2. Connect
computer-use cdp connect 9222

# 3. Snapshot (returns token-compact tree with @e1, @e2 element IDs)
computer-use cdp snapshot

# 4. Interact semantically
computer-use cdp click @e3
computer-use cdp fill @e4 "admin@test.com"

# 5. Capture visual frame & annotated labels
computer-use cdp screenshot /tmp/app-view.png

# 6. Check console errors or network failures
computer-use cdp errors
computer-use cdp console
```

### Why CDP is Preferred for Electron/Web:
1. **0 Pixel Guessing:** Elements have deterministic reference tags (`@e1`, `@e2`).
2. **Deep Inspection:** If a button click fails, `computer-use cdp errors` instantly tells you if an uncaught JavaScript error or failed network request occurred.
3. **Multi-Agent Concurrency:** Agent A runs on port `9222`, Agent B on port `9223`. Both agents execute simultaneously without interfering with each other.

---

## 3. Command Reference Summary

| Task | Command |
| :--- | :--- |
| **Start virtual display** | `computer-use screen start [display] [resolution]` |
| **Stop virtual display** | `computer-use screen stop [display]` |
| **Launch application** | `computer-use launch <cmd...> [--display :99]` |
| **Capture screenshot** | `computer-use screenshot [path.png] [--display :99]` |
| **Start screen recording** | `computer-use record start <path.mp4> [--display :99]` |
| **Stop screen recording** | `computer-use record stop` |
| **Click coordinates** | `computer-use click <x> <y> [--display :99]` |
| **Type text** | `computer-use type "<text>" [--display :99]` |
| **Send key / shortcut** | `computer-use key <key> [--display :99]` |
| **Connect CDP port** | `computer-use cdp connect <port>` |
| **Snapshot CDP DOM** | `computer-use cdp snapshot [port]` |
| **Click CDP element** | `computer-use cdp click <ref_or_selector>` |
| **Fill CDP input** | `computer-use cdp fill <ref> "<text>"` |
| **CDP Screenshot** | `computer-use cdp screenshot [output.png]` |
| **Check Console Logs** | `computer-use cdp console` / `computer-use cdp errors` |

# Screenshotter

Playwright-based screenshot tool that lets AI coding agents **see** web apps. Take before/after screenshots of UI changes so the agent can visually verify its own work without human eyeballs.

```
screenshot before → make edit → screenshot after → agent compares
```

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
```

### Requirements

- Python 3.10+
- Playwright (`pip install playwright`)
- Chromium (installed via `playwright install chromium`)

## Usage

### Standalone CLI

```bash
# Basic screenshot
python screenshot.py http://localhost:8501 output.png

# Full-page capture with custom viewport and wait time
python screenshot.py http://localhost:8501 output.png --full-page --width 1440 --height 900 --wait 5
```

#### Options

| Flag | Default | Description |
|------|---------|-------------|
| `--width` | 1280 | Viewport width in pixels |
| `--height` | 900 | Viewport height in pixels |
| `--wait` | 3.0 | Seconds to wait after page load (for JS rendering) |
| `--full-page` | off | Capture the full scrollable page, not just the viewport |

### Web UI

```bash
streamlit run screenshot.py
```

Opens a browser with a URL input, viewport controls, and a capture button. Screenshots display inline and save to `screenshots/`.

### As a Python module

```python
from screenshot import take_screenshot

take_screenshot("http://localhost:8501", "screenshots/home.png", full_page=True, wait=4.0)
```

### URL Sanitization

All URLs (CLI, web UI, and module) are validated before use:
- Must be `http` or `https` scheme
- Must have a valid hostname
- Non-ASCII characters are rejected (blocks unicode homograph attacks)
- Control characters are rejected

### The Ralph Loop (AI agent workflow)

This is the intended use case — an AI agent running a before/after visual check as part of its edit cycle. See `CLAUDE.md` for the step-by-step workflow that Claude Code follows.

```
 ┌─────────────┐
 │  Start App   │
 └──────┬──────┘
        ▼
 ┌─────────────┐
 │  Screenshot  │──→ screenshots/before.png
 │   "before"   │
 └──────┬──────┘
        ▼
 ┌─────────────┐
 │  Make Edit   │
 └──────┬──────┘
        ▼
 ┌─────────────┐
 │  Screenshot  │──→ screenshots/after.png
 │   "after"    │
 └──────┬──────┘
        ▼
 ┌─────────────┐
 │   Compare    │  (agent reads both images)
 └──────┬──────┘
        ▼
 ┌─────────────┐
 │  Stop App    │
 └─────────────┘
```

## Example: The Ralph Loop in Action

Here's a real example from this repo. The task: make the "Solar System HQ" headline smaller by 8pt and the subtitle larger by 8pt.

### Before

![Before — large title, small subtitle](screenshots/before.png)

The title uses Streamlit's default `st.title` (~32px) and the subtitle uses `st.caption` (~13px).

### The Edit

```python
# Before
st.title("🪐 Solar System HQ")
st.caption("A totally canned, zero-network-calls tour of our cosmic neighborhood")

# After
st.markdown('<h1 style="font-size: 24px;">🪐 Solar System HQ</h1>', unsafe_allow_html=True)
st.markdown('<p style="font-size: 21px; color: gray;">A totally canned, ...</p>', unsafe_allow_html=True)
```

### After

![After — smaller title, larger subtitle](screenshots/after.png)

The agent captured both screenshots, read them as images, and confirmed the sizing change landed correctly — no human verification needed.

## Demo App

`app.py` is the sample Streamlit dashboard (Solar System HQ) used in the example above. It uses hardcoded data and requires no network calls.

```bash
streamlit run app.py --server.port 8503 --server.headless true
```

## Project Structure

```
screenshotter/
├── screenshot.py        # The screenshot tool (standalone CLI + importable module)
├── app.py               # Demo Streamlit app for testing
├── requirements.txt     # Python dependencies
├── CLAUDE.md            # Instructions for Claude Code agent
├── screenshots/         # Output directory (created automatically)
│   ├── before.png
│   └── after.png
└── README.md
```

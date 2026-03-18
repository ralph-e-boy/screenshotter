# Screenshotter

## Visual Verification Tool

This project provides `screenshot.py` — a Playwright-based tool for capturing screenshots of running web apps. Use it to visually verify UI changes.

## The Ralph Loop

When making UI changes to a web app (Streamlit, React, etc.), follow this workflow:

### 1. Start the app in the background
```bash
streamlit run app.py --server.port 8503 --server.headless true &
```
Wait ~4 seconds for it to be ready.

### 2. Capture the "before" screenshot
```bash
python3 screenshot.py http://localhost:8503 screenshots/before.png --full-page --wait 4
```
Read the screenshot with the Read tool to see the current state.

### 3. Make the code change

### 4. Capture the "after" screenshot
Streamlit hot-reloads automatically, so just wait a few seconds then:
```bash
python3 screenshot.py http://localhost:8503 screenshots/after.png --full-page --wait 4
```
Read the screenshot with the Read tool and compare to the before.

### 5. Kill the server
```bash
pkill -f "streamlit run app.py"
```

## screenshot.py usage
```
python3 screenshot.py <url> <output_path> [--width 1280] [--height 900] [--wait 3] [--full-page]
```

Screenshots are saved to `screenshots/`. Always use `--full-page` for Streamlit apps to capture content below the fold.

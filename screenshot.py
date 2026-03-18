#!/usr/bin/env python3
"""
Screenshot tool for capturing web pages via Playwright/Chromium.

Usage:
    python screenshot.py <url> <output_path> [--width 1280] [--height 900] [--wait 3]

Examples:
    python screenshot.py http://localhost:8501 screenshots/before.png
    python screenshot.py http://localhost:8501 screenshots/after.png --wait 5
    python screenshot.py http://localhost:8501 screenshots/full.png --full-page
"""

import argparse
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright


def take_screenshot(
    url: str,
    output_path: str,
    width: int = 1280,
    height: int = 900,
    wait: float = 3.0,
    full_page: bool = False,
):
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(url, wait_until="networkidle")
        # Give Streamlit/Plotly extra time to finish rendering
        time.sleep(wait)
        page.screenshot(path=str(output), full_page=full_page)
        browser.close()

    print(f"Screenshot saved: {output} ({output.stat().st_size:,} bytes)")
    return str(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Screenshot a web page")
    parser.add_argument("url", help="URL to capture")
    parser.add_argument("output", help="Output image path")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--wait", type=float, default=3.0, help="Seconds to wait after page load")
    parser.add_argument("--full-page", action="store_true", help="Capture full scrollable page")
    args = parser.parse_args()

    take_screenshot(args.url, args.output, args.width, args.height, args.wait, args.full_page)

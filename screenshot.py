#!/usr/bin/env python3
"""
Screenshot tool for capturing web pages via Playwright/Chromium.

CLI usage:
    python screenshot.py <url> <output_path> [--width 1280] [--height 900] [--wait 3]

Streamlit usage:
    streamlit run screenshot.py
"""

import argparse
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright


def sanitize_url(url: str) -> str:
    """Validate and sanitize a URL. Rejects non-http(s) schemes and unicode tricks."""
    url = url.strip()

    # Reject any non-ASCII characters (blocks unicode homograph / smuggling attacks)
    if not url.isascii():
        raise ValueError(f"URL contains non-ASCII characters: {url!r}")

    # Reject control characters
    if re.search(r"[\x00-\x1f\x7f]", url):
        raise ValueError(f"URL contains control characters: {url!r}")

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"URL scheme must be http or https, got: {parsed.scheme!r}")

    if not parsed.hostname:
        raise ValueError(f"URL has no hostname: {url!r}")

    return url


def take_screenshot(
    url: str,
    output_path: str,
    width: int = 1280,
    height: int = 900,
    wait: float = 3.0,
    full_page: bool = False,
):
    url = sanitize_url(url)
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


def _streamlit_ui():
    """Streamlit frontend for the screenshot tool."""
    import streamlit as st

    st.set_page_config(page_title="Screenshotter", page_icon="📸")
    st.title("📸 Screenshotter")
    st.caption("Enter a URL to capture a screenshot")

    url = st.text_input("URL", placeholder="http://localhost:8501")
    col1, col2, col3 = st.columns(3)
    width = col1.number_input("Width", value=1280, min_value=320, max_value=3840)
    height = col2.number_input("Height", value=900, min_value=240, max_value=2160)
    wait = col3.number_input("Wait (sec)", value=3.0, min_value=0.0, max_value=30.0, step=0.5)
    full_page = st.checkbox("Full page")

    if st.button("Capture", type="primary") and url:
        try:
            clean_url = sanitize_url(url)
        except ValueError as e:
            st.error(str(e))
            return

        with st.spinner("Capturing..."):
            output_path = f"screenshots/capture_{int(time.time())}.png"
            take_screenshot(clean_url, output_path, int(width), int(height), wait, full_page)

        st.success(f"Saved to `{output_path}`")
        st.image(output_path)


# Detect if we're running under Streamlit or as a CLI script
if "streamlit" in sys.modules and hasattr(sys.modules["streamlit"], "runtime"):
    _streamlit_ui()
elif __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Screenshot a web page")
    parser.add_argument("url", help="URL to capture")
    parser.add_argument("output", help="Output image path")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--wait", type=float, default=3.0, help="Seconds to wait after page load")
    parser.add_argument("--full-page", action="store_true", help="Capture full scrollable page")
    args = parser.parse_args()

    take_screenshot(args.url, args.output, args.width, args.height, args.wait, args.full_page)

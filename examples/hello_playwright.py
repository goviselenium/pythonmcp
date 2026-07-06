"""Minimal Playwright hello-world.

Launches headless Chromium, navigates to a page, prints the title, and saves a
screenshot. Falls back to rendered inline HTML if there is no network access so
it can still prove the browser engine works.

Run: python3 examples/hello_playwright.py
"""

from __future__ import annotations

import sys

from playwright.sync_api import sync_playwright

TARGET_URL = "https://example.com"
SCREENSHOT_PATH = "playwright_hello.png"


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            page.goto(TARGET_URL, timeout=15000)
            source = TARGET_URL
        except Exception as exc:  # no network: prove the engine still renders
            print(f"Network navigation failed ({exc}); rendering inline HTML instead.")
            page.set_content(
                "<html><body><h1>Playwright is working!</h1>"
                "<p>Rendered offline via set_content.</p></body></html>"
            )
            source = "inline HTML"

        title = page.title()
        heading = page.text_content("h1")
        page.screenshot(path=SCREENSHOT_PATH, full_page=True)

        print(f"Source        : {source}")
        print(f"Page title    : {title!r}")
        print(f"H1 text       : {heading!r}")
        print(f"Screenshot    : {SCREENSHOT_PATH}")

        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

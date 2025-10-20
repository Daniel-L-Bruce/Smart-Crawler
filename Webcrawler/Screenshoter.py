

from playwright.sync_api import sync_playwright

def screenshot_page(url, filename="screenshot.png"):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.screenshot(path=filename, full_page=True)
        browser.close()

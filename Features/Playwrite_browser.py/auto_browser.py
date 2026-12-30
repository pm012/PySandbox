# pip install playwright
#  python -m playwright install

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)

    page = browser.new_page()

    page.goto("https://kroshka-cv.pp.ua")

    print("Page title:", page.title())

    page.screenshot(path="example.png")

    browser.close()
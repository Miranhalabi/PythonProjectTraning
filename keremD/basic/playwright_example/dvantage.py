from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://advantageonlineshopping.com/#/")

    user_link = page.locator("[ id='menuUser']")
    user_link.click()

    print (f"Page URL: {page.url}")

    browser.close()
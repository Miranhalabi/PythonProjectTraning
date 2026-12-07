from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.starbucks.com/")

    page.get_by_text("Gift Cards").click()

    button = page.get_by_role("button", name="Check balance")

    expect(button).to_have_text("Check balance")

    print("Test end")

    browser.close()
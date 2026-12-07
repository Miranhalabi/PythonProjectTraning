from time import sleep

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")
    expect(page.get_by_text("Bank Manager")).to_be_visible()
    #sleep(2)
    buttons = page.query_selector_all("[class='btn btn-primary btn-lg']")
    buttons[0].click()
    print ("test end")
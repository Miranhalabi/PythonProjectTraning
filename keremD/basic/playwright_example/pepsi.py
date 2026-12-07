import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.pepsi.com/")


    current_url = page.url

    contact_button_clickable = page.locator("[data-text='Contact']")
    time.sleep(2)
    contact_button_clickable.click()

    assert current_url == "https://www.pepsi.com/", "Login failed due to incorrect URL"

    buttons_check = page.query_selector_all("[class='nav-link-text']")
    buttons_list = []
    for button in buttons_check:
        buttons_list.append(button)
    list_length=len(buttons_list)
    if list_length == 6 :
        print(f"There are 6 buttons")
    else:
        print(f"There are {list_length} buttons")

    print(f"Page URL = {page.url}")
    browser.close()
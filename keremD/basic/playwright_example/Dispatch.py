from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://parcel-pulse-and-pilots.lovable.app/")

    page.get_by_text("Drivers").click()

    driver_button = page.locator("[id='nav-drivers']")
    driver_button.click()

driver_page = driver_button.inner_text("https://parcel-pulse-and-pilots.lovable.app/drivers")

print(driver_page)
print("Test end")
browser.close()
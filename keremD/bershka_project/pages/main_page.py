import time
from gzip import WRITE


class MainPage:

    def __init__(self, page):
        self.page = page

    def get_page_title(self):
        return self.page.title()

    def click_women(self):
        women = self.page.query_selector("[href='/gb/h-woman.html']")
        women.click()

    def click_men(self):
        men = self.page.get_by_text("MEN", exact=True)
        men.click()

    def click_influencers(self):
        influencers = self.page.get_by_text("BY INFLUENCERS", exact=True)
        influencers.click()

    def get_tabs_text(self):
        tabs = self.page.query_selector_all(".section-item__label")
        return [tab.inner_text().strip() for tab in tabs]

    def click_search(self):
        self.page.locator("[class='top-bar-search-bar']").click()

    def search_product(self, product_name):
        search =self.page.get_by_placeholder("WRITE HERE")
        search.fill(product_name)
        self.page.keyboard.press("Enter")
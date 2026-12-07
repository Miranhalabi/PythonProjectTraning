class ProductPage:
    def __init__(self, page):
        self.page = page


    def verify_prices_content(self):
        prices = self.page.query_selector_all("[class='inventory_item_price']")
        for price in prices:
            text = price.inner_text()
            print (text)
            if "$" in text:
                print ("price contains $")

    def verify_header_titel(self):
        titel_swag_labs = self.page.get_by_text("Swag Labs").inner_text()
        return titel_swag_labs



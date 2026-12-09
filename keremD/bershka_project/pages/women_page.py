class WomenPage:

    def __init__(self, page):
        self.page = page

    def get_page_title(self):
        return self.page.title()

    def get_current_url(self):
        return self.page.url

    def get_products_images(self):
        images = self.page.query_selector_all("img.image-item")
        return images

    def get_products_images_count(self):
        images = self.get_products_images()
        return len(images)

    def get_product_names(self):
        names = self.page.query_selector_all("[class='product-title bds-typography-label-m-highlight']")
        return [name.inner_text().strip() for name in names]

    def get_product_names_count(self):
        names = self.get_product_names()
        return len(names)

    def get_first_product_price(self):
       prices = self.page.query_selector_all("[class*='current-price-elem-cxc']")
       return prices[0].inner_text().strip()
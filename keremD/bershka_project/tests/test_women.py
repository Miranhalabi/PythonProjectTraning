import time
from time import sleep

from pages.main_page import MainPage
from pages.women_page import WomenPage


def test_women_page(setup_playwright):
    page = setup_playwright

    main_page = MainPage(page)
    main_page.click_women()
    women_page = WomenPage(page)
    assert women_page.get_current_url() == "https://www.bershka.com/gb/h-woman.html"


def test_women_products_images(setup_playwright):
    page = setup_playwright
    main_page = MainPage(page)
    main_page.click_women()
    women_page = WomenPage(page)
    images_count = women_page.get_products_images_count()
    assert images_count > 0


def test_first_product_price(setup_playwright):
    page = setup_playwright

    main_page = MainPage(page)
    main_page.click_women()
    time.sleep(3)          # Added sleep because the website takes time to load the page and search results.
    main_page.click_search()
    time.sleep(3)
    main_page.click_search()
    main_page.search_product("Top")
    women_page = WomenPage(page)
    time.sleep(3)
    price = women_page.get_first_product_price()

    assert price.startswith("£")
    assert price[1:].replace(".", "").isdigit()
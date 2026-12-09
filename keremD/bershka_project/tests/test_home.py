from pages.main_page import MainPage


def test_home_page(setup_playwright):

    page = setup_playwright
    main_page = MainPage(page)
    title = main_page.get_page_title()
    assert title == "Latest trends in Women's and Men's clothing | Bershka"




def test_women_category(setup_playwright):
    page = setup_playwright
    main_page = MainPage(page)
    main_page.click_women()
    assert "woman" in page.url.lower(), "Women category did not open"


def test_men_category(setup_playwright):
    page = setup_playwright
    main_page = MainPage(page)
    main_page.click_men()
    assert "man" in page.url.lower(), "Men category did not open"


def test_influencers_category(setup_playwright):
    page = setup_playwright
    main_page = MainPage(page)
    main_page.click_influencers()
    assert "influencer" in page.url.lower(), "Influencers category did not open"

def test_tabs_text(setup_playwright):
    page = setup_playwright
    main_page = MainPage(page)
    main_page.click_women()
    tabs = main_page.get_tabs_text()
    print(tabs)
    assert "WOMEN" in tabs
    assert "MEN" in tabs
    assert "BY INFLUENCERS" in tabs
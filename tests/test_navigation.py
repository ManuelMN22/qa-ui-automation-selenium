import inspect
from src.config import BASE_URL
from src.pages.home_page import HomePage
from src.pages.querying_page import QueryingPage

def test_opens_querying_section_from_home(driver):
    home = HomePage(driver, BASE_URL)
    home.open("/")
    assert "Kitchen Sink" in home.title_text()

    # "Querying" link exists on the home list (partial match works)
    home.click_link_by_partial_text("Query")

    assert "/commands/querying" in driver.current_url

    querying = QueryingPage(driver, BASE_URL)
    assert "Querying" in querying.title_text()
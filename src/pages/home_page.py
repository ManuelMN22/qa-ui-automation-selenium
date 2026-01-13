from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class HomePage(BasePage):
    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)

    HOME_LIST = (By.CSS_SELECTOR, ".home-list")
    H1 = (By.CSS_SELECTOR, "h1")

    def title_text(self):
        return self.wait_visible(self.H1).text

    def click_link_by_partial_text(self, partial_text: str):
        home_list = self.wait_visible(self.HOME_LIST)
        home_list.find_element(By.PARTIAL_LINK_TEXT, partial_text).click()
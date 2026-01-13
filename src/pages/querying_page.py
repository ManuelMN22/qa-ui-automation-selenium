from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class QueryingPage(BasePage):
    H1 = (By.CSS_SELECTOR, "h1")

    def title_text(self):
        return self.wait_visible(self.H1).text
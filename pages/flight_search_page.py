from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from pages.base_page import BasePage

class FlightSearchPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://dev.tixia.com/en")
        self.driver.maximize_window()

    def select_trip_type(self, trip_type="oneway"):
        if trip_type == "round":
            btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="flight-search-round-trip-radio"]')))
            btn.click()

    def input_origin_destination(self, origin="Jakarta", dest="Surabaya"):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="flight-search-origin-button"]'))).click()
        input_origin = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter city or airport name']")))
        input_origin.clear()
        input_origin.send_keys(origin)
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Soekarno-Hatta International Airport')]"))).click()

        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="flight-search-destination-button"]'))).click()
        input_dest = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter city or airport name']")))
        input_dest.clear()
        input_dest.send_keys(dest)
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Juanda International Airport')]"))).click()

    def select_date(self, depart_date="2025-08-19", return_date=None):
        if return_date:
            self.driver.find_element(By.CSS_SELECTOR, 'button[data-testid="flight-search-round-trip-date-button"]').click()
        else:
            self.driver.find_element(By.CSS_SELECTOR, 'button[data-testid="flight-search-departure-date-button"]').click()

        date_xpath = f"//td[@class='rdp-day' and @data-day='{depart_date}']"
        self.wait.until(EC.element_to_be_clickable((By.XPATH, date_xpath))).click()

        if return_date:
            return_xpath = f"//td[@class='rdp-day' and @data-day='{return_date}']"
            self.wait.until(EC.element_to_be_clickable((By.XPATH, return_xpath))).click()

    def set_passenger(self, adult=1, child=0, infant=0, seat_class="economy"):
        self.driver.find_element(By.CSS_SELECTOR, 'button[data-testid="flight-search-passenger-button"]').click()
        time.sleep(1)
        # Adult
        for _ in range(adult - 1):
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(text(), 'Adult')]/following::button[contains(@class, 'w-8')][2]"))).click()
            time.sleep(0.5)
        # Child
        for _ in range(child):
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(text(), 'Child')]/following::button[contains(@class, 'w-8')][2]"))).click()
            time.sleep(0.5)
        # Infant
        for _ in range(infant):
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(text(), 'Infant')]/following::button[contains(@class, 'w-8')][2]"))).click()
            time.sleep(0.5)
        # Class
        self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//input[@type='radio' and @value='{seat_class}']"))).click()
        # Save
        self.driver.find_element(By.XPATH, "//button[translate(normalize-space(text()), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')='save']").click()

    def click_search(self):
        self.driver.find_element(By.XPATH, "//*[contains(text(), 'Search')]").click()
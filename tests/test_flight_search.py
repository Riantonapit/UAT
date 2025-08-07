import pytest
from selenium import webdriver
from pages.flight_search_page import FlightSearchPage
from utils.excel_reader import ExcelReader

@pytest.mark.parametrize("test_case", ExcelReader("_TIXIA Test Case (2).xlsx").get_test_cases())
def test_flight_search(test_case):
    driver = webdriver.Chrome()
    flight_page = FlightSearchPage(driver)

    try:
        flight_page.open()
        flight_page.select_trip_type(test_case["trip_type"])
        flight_page.input_origin_destination(test_case["origin"], test_case["destination"])
        flight_page.select_date(test_case["depart_date"], test_case["return_date"])
        flight_page.set_passenger(
            adult=test_case["adult"],
            child=test_case["child"],
            infant=test_case["infant"],
            seat_class=test_case["seat_class"]
        )
        flight_page.click_search()

        # Bisa ditambahkan assertion berdasarkan hasil pencarian
        # Contoh:
        assert "Select your flight" in driver.page_source

    finally:
        driver.quit()

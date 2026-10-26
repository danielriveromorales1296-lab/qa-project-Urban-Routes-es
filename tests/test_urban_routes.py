from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from pages.urban_routes_page import UrbanRoutesPage
from data import data

class TestUrbanRoutes:

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        self.driver = webdriver.Chrome(options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    def test_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        element = self.driver.find_element(*self.routes_page.comfort_tariff)
        assert "active" in element.get_attribute("class")

    def test_fill_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        self.routes_page.set_phone(phone_number)
        assert self.routes_page.get_phone() == phone_number

    def test_fill_card_data(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        assert self.routes_page.get_card_assert()

    def test_set_message_for_driver(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        self.routes_page.set_message_for_driver(data.message_for_driver)
        assert self.routes_page.get_message_for_driver_assert() == data.message_for_driver

    def test_select_blanket_tissues_switch(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        self.routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.select_blanket_tissues_switch()
        element = self.driver.find_element(*self.routes_page.blanket_tissues_switch)
        assert element.is_selected()


    def test_add_ice_cream(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        self.routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.select_blanket_tissues_switch()
        self.routes_page.add_ice_cream()
        assert self.driver.find_element(*self.routes_page.ice_cream_counter).text == "2"


    def test_get_taxi_search_modal(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        self.routes_page.set_phone(phone_number)
        self.routes_page.click_next_button()
        self.routes_page.set_code_sms()
        self.routes_page.click_confirm_button()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        self.routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.select_blanket_tissues_switch()
        self.routes_page.add_ice_cream()
        self.routes_page.click_order_taxi_button()
        taxi_result = self.routes_page.get_taxi_search_modal()
        assert taxi_result.is_displayed()

    def test_get_see_order_header_title(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_taxi_button()
        self.routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        self.routes_page.set_phone(phone_number)
        self.routes_page.click_next_button()
        self.routes_page.set_code_sms()
        self.routes_page.click_confirm_button()
        self.routes_page.click_pay_method_button()
        self.routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_cvv(card_code)
        self.routes_page.click_accept_button()
        self.routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(self.routes_page.overlay))
        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.select_blanket_tissues_switch()
        self.routes_page.add_ice_cream()
        self.routes_page.click_order_taxi_button()
        taxi_result = self.routes_page.get_taxi_search_modal()
        assert taxi_result.is_displayed()
        header_title_result = self.routes_page.get_see_order_header_title()
        assert header_title_result

    def teardown_method(self):
        self.driver.quit()

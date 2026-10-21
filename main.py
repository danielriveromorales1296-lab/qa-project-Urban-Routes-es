import time

from selenium.webdriver.edge import options

import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    comfort_tariff = (By.XPATH, "//div[@class='tcard-title'][text()='Comfort']/..")
    taxi_button = (By.XPATH, "//button[text()='Pedir un taxi']")
    phone_field = (By.ID, 'phone')
    phone_button = (By.XPATH, "//div[@class='np-text'][text()='Número de teléfono']/..")
    next_button = (By.XPATH, "//button[text()='Siguiente'][@class='button full']")
    phone_code = (By.ID, 'code')
    confirm_button = (By.XPATH, "//button[text()='Confirmar'][@class='button full']")
    pay_method_button = (By.XPATH, "//div[@class='pp-text'][text()='Método de pago']/..")
    add_card_button = (By.XPATH, "//div[@class='pp-title'][text()='Agregar tarjeta']/..")
    card_number_field = (By.ID, 'number')
    cvv_field = (By.NAME, 'code')
    accept_button = (By.XPATH, "//button[text()='Agregar']")
    card_assert = (By.ID, 'card-1')
    close_button = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    message_for_driver_field = (By.ID, 'comment')
    overlay = (By.CLASS_NAME, 'overlay')
    blanket_tissues_switch = (By.XPATH, "//div[text()='Manta y pañuelos']/..//input[@class='switch-input']")
    span_slider_click = (By.XPATH, "//div[text()='Manta y pañuelos']/..//input[@class='switch-input']/following-sibling::span")
    ice_cream_plus_button = (By.XPATH, "//div[text()='Helado']/following-sibling::div[@class='r-counter']//div[@class='counter-plus']")
    ice_cream_counter = (By.XPATH, "//div[text()='Helado']/following-sibling::div[@class='r-counter']//div[@class='counter-value']")
    order_taxi_button = (By.XPATH, "/html/body/div/div/div[3]/div[4]")
    taxi_search_modal = (By.CLASS_NAME, 'order-body')


    def __init__(self, driver):
        self.driver = driver
        self.see_order_header_title = (By.CLASS_NAME, "order-header-title")

    def set_from(self, from_address):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.from_field))
        elemento.send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def select_comfort_tariff(self):
        self.driver.find_element(*self.comfort_tariff).click()

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, From, to):
        self.set_from(From)
        self.set_to(to)

    def click_taxi_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.taxi_button))
        elemento.click()

    def set_phone(self, phone_number):
        elemento = WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable(self.phone_button))
        elemento.click()
        elemento = WebDriverWait(self.driver, 10).until(
                expected_conditions.presence_of_element_located(self.phone_field))
        elemento.send_keys(phone_number)

    def click_next_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.next_button))
        elemento.click()

    def set_code_sms(self):
        phone_code_field = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.phone_code))
        code_sms = retrieve_phone_code(self.driver)
        phone_code_field.send_keys(code_sms)

    def click_confirm_button(self):
        confirm_button_element = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.confirm_button))
        confirm_button_element.click()

    def get_phone(self):
        return self.driver.find_element(*self.phone_field).get_property('value')


    def set_card_number(self, number):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.card_number_field))
        elemento.send_keys(number)
        elemento.send_keys(Keys.TAB)

    def set_cvv(self, code):
        cvv = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.cvv_field))
        cvv.send_keys(code)
        cvv.send_keys(Keys.TAB)

    def click_pay_method_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.pay_method_button))
        elemento.click()

    def click_add_card_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_button))
        elemento.click()

    def click_accept_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.accept_button))
        elemento.click()

    def get_link_button_disabled(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.accept_button))
        return elemento.get_property('disabled')

    def get_card_assert(self):
        elemento = WebDriverWait (self.driver, 5).until(expected_conditions.presence_of_element_located(self.card_assert))
        return elemento.get_property('checked')

    def click_close_payment_button(self):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.close_button))
        elemento.click()


    def set_message_for_driver(self, message):
        elemento = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.message_for_driver_field))
        elemento.send_keys(message)

    def get_message_for_driver_assert(self):
        elemento = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located(self.message_for_driver_field))
        return elemento.get_property('value')

    def select_blanket_tissues_switch(self):
        self.driver.find_element(*self.span_slider_click).click()


    def add_ice_cream(self):
        elemento = WebDriverWait(self.driver, 100).until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus_button))
   #     self.driver.execute_script("arguments[0].scrollIntoView(true);", elemento)
        elemento.click()
        elemento.click()


    def click_order_taxi_button(self):
        elemento = WebDriverWait(self.driver, 100).until(
            expected_conditions.element_to_be_clickable(self.order_taxi_button))
        elemento.click()

    def get_taxi_search_modal(self):
        find_taxi = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.taxi_search_modal))
        return find_taxi

    def get_see_order_header_title(self):
        order_header = WebDriverWait(self.driver, 100).until(
            expected_conditions.text_to_be_present_in_element(self.see_order_header_title, "El conductor llegará en"))
        return order_header





class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=options)




    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort_tariff(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        element = self.driver.find_element(*routes_page.comfort_tariff)
        assert "active" in element.get_attribute("class")

    def test_fill_phone_number(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        routes_page.set_phone(phone_number)
        assert routes_page.get_phone() == phone_number

    def test_fill_card_data(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()  #falta agregar método para cerrar
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        assert routes_page.get_card_assert()

    def test_set_message_for_driver(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        routes_page.set_message_for_driver(data.message_for_driver)
        assert routes_page.get_message_for_driver_assert() == data.message_for_driver

    def test_select_blanket_tissues_switch(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()
        routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        routes_page.set_message_for_driver(data.message_for_driver)
        routes_page.select_blanket_tissues_switch()
        element = self.driver.find_element(*routes_page.blanket_tissues_switch)
        assert element.is_selected()


    def test_add_ice_cream(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()
        routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        routes_page.set_message_for_driver(data.message_for_driver)
        routes_page.select_blanket_tissues_switch()
        routes_page.add_ice_cream()
        assert self.driver.find_element(*routes_page.ice_cream_counter).text == "2"


    def test_get_taxi_search_modal(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        routes_page.set_phone(phone_number)
        routes_page.click_next_button()
        routes_page.set_code_sms()
        routes_page.click_confirm_button()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()
        routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        routes_page.set_message_for_driver(data.message_for_driver)
        routes_page.select_blanket_tissues_switch()
        routes_page.add_ice_cream()
        routes_page.click_order_taxi_button()
        taxi_result = routes_page.get_taxi_search_modal()
        assert taxi_result.is_displayed()

    def test_get_see_order_header_title(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi_button()
        routes_page.select_comfort_tariff()
        phone_number = data.phone_number
        routes_page.set_phone(phone_number)
        routes_page.click_next_button()
        routes_page.set_code_sms()
        routes_page.click_confirm_button()
        routes_page.click_pay_method_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_cvv(card_code)
        routes_page.click_accept_button()
        routes_page.click_close_payment_button()
        WebDriverWait(self.driver, 5).until(
            expected_conditions.invisibility_of_element_located(routes_page.overlay))
        routes_page.set_message_for_driver(data.message_for_driver)
        routes_page.select_blanket_tissues_switch()
        routes_page.add_ice_cream()
        routes_page.click_order_taxi_button()
        taxi_result = routes_page.get_taxi_search_modal()
        assert taxi_result.is_displayed()
        header_title_result = routes_page.get_see_order_header_title()
        assert header_title_result



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

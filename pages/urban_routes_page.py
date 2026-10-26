from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from helpers.retrive_phone_code import retrieve_phone_code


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

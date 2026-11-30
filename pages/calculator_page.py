from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:

    _first = (By.CSS_SELECTOR, "input[ng-model='a']")
    _second = (By.CSS_SELECTOR, "input[ng-model='b']")
    _operation = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _result = (By.CLASS_NAME, "result")
    _plus_a = (By.CSS_SELECTOR, "button[ng-click='inca()']")
    _minus_a = (By.CSS_SELECTOR, "button[ng-click='deca()']")
    _plus_b = (By.CSS_SELECTOR, "button[ng-click='incb()']")
    _minus_b = (By.CSS_SELECTOR, "button[ng-click='decb()']")

    def __init__(self, driver):
        self.driver = driver
        self.driver.get("https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/")

    def enter_first_number(self, num):
        field = self.driver.find_element(*self._first)
        field.clear()
        field.send_keys(str(num))

    def enter_second_number(self, num):
        field = self.driver.find_element(*self._second)
        field.clear()
        field.send_keys(str(num))

    def select_operation(self, op):
        box = Select(self.driver.find_element(*self._operation))
        box.select_by_visible_text(op)

    def inc_first(self):
        self.driver.find_element(*self._plus_a).click()

    def dec_first(self):
        self.driver.find_element(*self._minus_a).click()

    def inc_second(self): 
        self.driver.find_element(*self._plus_b).click()

    def dec_second(self): 
        self.driver.find_element(*self._minus_b).click()

    def get_result(self):
        def ready(driver):
            text = driver.find_element(*self._result).text
            if "=" in text and "{{" not in text:
                return text
            return False

        text = WebDriverWait(self.driver, 10).until(ready)
        return text.split("=")[1].strip()

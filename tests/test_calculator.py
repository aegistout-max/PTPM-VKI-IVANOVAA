import unittest
from time import sleep

from selenium import webdriver

from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Firefox()
        self.page = CalculatorPage(self.driver)

    def tearDown(self):
        self.driver.quit()

    def test_add(self):
        self.page.enter_first_number(12)
        sleep(2)
        self.page.select_operation("+")
        sleep(2)
        self.page.enter_second_number(7)
        sleep(2)
        self.assertEqual(self.page.get_result(), "19")

    def test_sub(self):
        self.page.enter_first_number(10)
        sleep(2)
        self.page.select_operation("-")
        sleep(2)
        self.page.enter_second_number(4)
        sleep(2)
        self.assertEqual(self.page.get_result(), "6")

    def test_mul(self):
        self.page.enter_first_number(6)
        sleep(2)
        self.page.select_operation("*")
        sleep(2)
        self.page.enter_second_number(7)
        sleep(2)
        self.assertEqual(self.page.get_result(), "42")

    def test_div(self):
        self.page.enter_first_number(10)
        sleep(2)
        self.page.select_operation("/")
        sleep(2)
        self.page.enter_second_number(4)
        sleep(2)
        self.assertEqual(self.page.get_result(), "2.5")

    def test_div_by_zero(self): 
        self.page.enter_first_number(5)
        sleep(2)
        self.page.select_operation("/")
        self.page.enter_second_number(0)
        sleep(2)
        self.assertEqual(self.page.get_result(), "null")

    def test_zeros(self):
        self.page.enter_first_number(0)
        sleep(2)
        self.page.select_operation("+")
        sleep(2)
        self.page.enter_second_number(0)
        sleep(2)
        self.assertEqual(self.page.get_result(), "0")

    def test_negative(self):
        self.page.enter_first_number(-4)
        sleep(2)
        self.page.select_operation("-")
        sleep(2)
        self.page.enter_second_number(6)
        sleep(2)
        self.assertEqual(self.page.get_result(), "-10")

    def test_first_plus_button(self):
        self.page.inc_first()
        sleep(2)
        self.page.inc_first()
        sleep(2)
        self.page.select_operation("+")
        sleep(2)
        self.page.enter_second_number(3)
        sleep(2)
        self.assertEqual(self.page.get_result(), "5")

    def test_first_minus_button(self):
        self.page.dec_first()
        sleep(2)
        self.page.select_operation("*")
        sleep(2)
        self.page.enter_second_number(8)
        sleep(2)
        self.assertEqual(self.page.get_result(), "-8")

    def test_second_plus_button(self): 
        self.page.enter_first_number(3)
        sleep(2)
        self.page.inc_second() 
        sleep(2)
        self.page.select_operation("*")
        sleep(2)
        self.assertEqual(self.page.get_result(), "3")

    def test_second_minus_button(self):
        self.page.enter_first_number(10)
        sleep(2)
        self.page.select_operation("*")
        sleep(2)
        self.page.dec_second()
        sleep(2)
        self.assertEqual(self.page.get_result(), "-10")

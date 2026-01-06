import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import time

 

def test_add_and_remove_product(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_to_cart("add-to-cart-sauce-labs-backpack")
    inventory.remove_product_from_cart("remove-sauce-labs-backpack")

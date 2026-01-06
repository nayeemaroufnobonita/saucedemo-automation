import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import time


def test_complete_checkout(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_to_cart("add-to-cart-sauce-labs-backpack")
  
    cart = CartPage(driver)
    cart.go_to_cart()
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_information("Nayeema", "Rouf", "1217")
    checkout.continue_checkout()
    checkout.finish_checkout()

from selenium.webdriver.common.by import By 
class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def add_product_to_cart(self, product_id):
        self.driver.find_element(By.ID, product_id).click()

    def remove_product_from_cart(self, remove_id):
        self.driver.find_element(By.ID, remove_id).click()


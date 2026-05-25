import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ItemStockPage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    ITEM_CATEGORY = (By.XPATH, "//select[@formcontrolname='item_type_id']")
    ITEM = (By.XPATH, "//select[@formcontrolname='inventory_item_id']")
    SUPPLIER = (By.XPATH, "//select[@formcontrolname='item_supplier_id']")
    STORE = (By.XPATH, "//select[@formcontrolname='item_store_id']")

    ITEM_CATEGORY_OPTION = (By.XPATH, "//*[normalize-space()='IT component']")
    ITEM_OPTION = (By.XPATH, "//*[normalize-space()='test item']")
    SUPPLIER_OPTION = (By.XPATH, "//*[contains(normalize-space(),'Test Supplier')]")
    STORE_OPTION = (By.XPATH, "//*[contains(normalize-space(),'Test Store')]")

    QUANTITY = (By.XPATH, "//input[@placeholder='Enter Quantity']")
    DATE = (By.XPATH, "//input[@type='date' or contains(@placeholder,'dd-mm-yyyy')]")
    PURCHASE_PRICE = (By.XPATH, "//input[@placeholder='Enter Purchase Price']")
    DESCRIPTION = (By.XPATH, "//input[@placeholder='Enter Description']")

    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Submit']")
    UPDATE_BUTTON = (By.XPATH, "//button[normalize-space()='Update']")

    EDIT_BUTTON = (
        By.XPATH,
        "//mat-icon[normalize-space()='edit']"
    )

    DELETE_BUTTON = (
        By.XPATH,
        "//mat-icon[normalize-space()='delete']"
    )

    YES_DELETE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Yes, delete It!']"
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def scroll(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )
        time.sleep(0.5)
        return element

    def click(self, locator):
        element = self.scroll(locator)
        try:
            self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)
        time.sleep(1.2)

    def enter_text(self, locator, text):
        element = self.scroll(locator)
        element.clear()
        element.send_keys(text)
        time.sleep(0.7)

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def select_item_category(self):
        self.click(self.ITEM_CATEGORY)
        self.click(self.ITEM_CATEGORY_OPTION)

    def select_item(self):
        self.click(self.ITEM)
        self.click(self.ITEM_OPTION)

    def select_supplier(self):
        element = self.scroll(self.SUPPLIER)
        element.click()
        element.send_keys("Test supplier")

        option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(),'Test supplier')]")
            )
        )
        option.click()

    def select_store(self):
        element = self.scroll(self.STORE)
        element.click()
        element.send_keys("Test Store")

        option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(),'Test Store')]")
            )
        )
        option.click()

    #def select_supplier(self):
    #    self.click(self.SUPPLIER)
    #    self.click(self.SUPPLIER_OPTION)

    #def select_store(self):
    #    self.click(self.STORE)
    #    self.click(self.STORE_OPTION)

    def enter_quantity(self, quantity):
        self.enter_text(self.QUANTITY, quantity)

    def enter_date(self, date):
        self.enter_text(self.DATE, date)

    def enter_purchase_price(self, price):
        self.enter_text(self.PURCHASE_PRICE, price)

    def enter_description(self, description):
        self.enter_text(self.DESCRIPTION, description)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def click_edit(self):
        self.click(self.EDIT_BUTTON)

    def click_update(self):
        self.click(self.UPDATE_BUTTON)

    def click_delete(self):
        self.click(self.DELETE_BUTTON)

    def confirm_delete(self):
        self.click(self.YES_DELETE_BUTTON)
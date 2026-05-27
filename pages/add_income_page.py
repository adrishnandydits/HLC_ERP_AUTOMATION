import time
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class AddIncomePage:
    # Login locators
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    # Add Income page locators
    INCOME_HEAD_DROPDOWN = (By.XPATH, "/html[1]/body[1]/app-root[1]/app-content-layout[1]/div[1]/div[1]/div[1]/div[3]/main[1]/app-add-income[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/select[1]")
    INCOME_HEAD_OPTION = (By.XPATH, "//*[normalize-space()='Income Head']")

    NAME = (By.XPATH, "//input[@placeholder='Enter Name']")
    INVOICE_NUMBER = (By.XPATH, "//input[@placeholder='Enter Invoice Number']")
    DATE = (By.XPATH, "//input[@type='date' or @placeholder='Enter Date']")
    AMOUNT = (By.XPATH, "//input[@placeholder='Enter Amount']")
    DESCRIPTION = (By.XPATH, "//input[@placeholder='Enter Description']")

    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Submit']")
    UPDATE_BUTTON = (By.XPATH, "//button[normalize-space()='Update']")
    CANCEL_BUTTON = (By.XPATH, "//button[normalize-space()='Cancel']")

    EDIT_BUTTON = (By.XPATH, "//mat-icon[normalize-space()='edit']")
    DELETE_BUTTON = (By.XPATH, "//mat-icon[normalize-space()='delete']")

    YES_DELETE_BUTTON = (By.XPATH, "//button[normalize-space()='Yes, delete It!']")

    BODY = (By.XPATH, "//body")

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_page(self):
        self.wait.until(EC.presence_of_element_located(self.BODY))
        time.sleep(1)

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
        time.sleep(1)

    def enter_text(self, locator, text):
        element = self.scroll(locator)
        element.clear()
        element.send_keys(text)
        time.sleep(0.7)

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def select_first_valid_option(self, locator, field_name):
        invalid_options = [
            "select",
            "--select--",
            "-select-",
            "select user type",
            "issued to",
            "issued by",
            "item category",
            "item"
        ]

        end_time = time.time() + 30

        while time.time() < end_time:
            try:
                element = self.scroll(locator)
                select = Select(element)

                valid_options = [
                    option.text.strip()
                    for option in select.options
                    if option.text.strip()
                    and option.text.strip().lower() not in invalid_options
                ]

                if len(valid_options) > 0:
                    selected_text = valid_options[0]
                    select.select_by_visible_text(selected_text)

                    self.driver.execute_script(
                        """
                        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                        arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                        arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
                        """,
                        element
                    )

                    time.sleep(2)

                    selected_value = Select(element).first_selected_option.text.strip()

                    if selected_value and selected_value.lower() not in invalid_options:
                        return selected_value

            except StaleElementReferenceException:
                time.sleep(1)
            except Exception:
                time.sleep(1)

            time.sleep(1)

        raise AssertionError(
            f"No valid {field_name} option found or selected after waiting 30 seconds."
        )

    def select_income_head(self):
        return self.select_first_valid_option(
            self.INCOME_HEAD_DROPDOWN,
            "Select income head"
        )

    #def select_income_head(self):
        self.click(self.INCOME_HEAD_DROPDOWN)
        time.sleep(1)
        self.click(self.INCOME_HEAD_OPTION)

    def enter_name(self, name):
        self.enter_text(self.NAME, name)

    def enter_invoice_number(self, invoice):
        self.enter_text(self.INVOICE_NUMBER, invoice)

    def enter_date(self, date):
        self.enter_text(self.DATE, date)

    def enter_amount(self, amount):
        self.enter_text(self.AMOUNT, amount)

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
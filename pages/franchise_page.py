from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FranchisePage:

    EMAIL = (
        By.XPATH,
        "//input[@type='email' or @name='email']"
    )

    PASSWORD = (
        By.XPATH,
        "//input[@type='password' or @name='password']"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Login']"
    )

    NAME = (
        By.XPATH,
        "//label[contains(normalize-space(),'Name')]/following::input[1]"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )

    UPDATE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Update']"
    )

    CANCEL_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Cancel']"
    )

    YES_DELETE_BUTTON = (
        By.XPATH,
        "//button[contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'yes') "
        "and contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'delete')]"
    )

    TABLE_ROWS = (
        By.XPATH,
        "//table//tbody//tr"
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def scroll_into_view(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

    def click(self, locator):

        element = self.wait_clickable(locator)

        self.scroll_into_view(element)

        try:
            self.driver.execute_script(
                "arguments[0].click();",
                element
            )

        except Exception:
            element.click()

    def enter_text(self, locator, text):

        element = self.wait_visible(locator)

        self.scroll_into_view(element)

        element.clear()

        element.send_keys(text)

    def get_exact_row_by_values(
            self,
            expected_values,
            retries=10
    ):

        expected_values = [
            str(value).strip().lower()
            for value in expected_values
        ]

        for _ in range(retries):

            rows = self.driver.find_elements(
                *self.TABLE_ROWS
            )

            for row in rows:

                row_text = " ".join(
                    row.text.lower().split()
                )

                if all(
                        value in row_text
                        for value in expected_values
                ):
                    return row

            # wait before retry
            import time
            time.sleep(1)

        table_text = ""

        try:
            table_text = self.driver.find_element(
                By.XPATH,
                "//table//tbody"
            ).text

        except Exception:
            pass

        raise AssertionError(
            f"\nExpected row values: {expected_values}"
            f"\nActual table data:\n{table_text}"
        )


    def click_edit_for_exact_row(
        self,
        expected_values
    ):

        row = self.get_exact_row_by_values(
            expected_values
        )

        edit_button = row.find_element(
            By.XPATH,
            "(.//button)[1]"
        )

        self.scroll_into_view(edit_button)

        try:
            self.driver.execute_script(
                "arguments[0].click();",
                edit_button
            )

        except Exception:
            edit_button.click()

    def click_delete_for_exact_row(
        self,
        expected_values
    ):

        row = self.get_exact_row_by_values(
            expected_values
        )

        delete_button = row.find_element(
            By.XPATH,
            "(.//button)[last()]"
        )

        self.scroll_into_view(delete_button)

        try:
            self.driver.execute_script(
                "arguments[0].click();",
                delete_button
            )

        except Exception:
            delete_button.click()

    def login(self, email, password):

        self.enter_text(
            self.EMAIL,
            email
        )

        self.enter_text(
            self.PASSWORD,
            password
        )

        self.click(self.LOGIN_BUTTON)

    def enter_name(self, name):

        self.enter_text(
            self.NAME,
            name
        )

    def click_submit(self):

        self.click(self.SUBMIT_BUTTON)

    def click_update(self):

        self.click(self.UPDATE_BUTTON)

    def click_cancel(self):

        self.click(self.CANCEL_BUTTON)

    def confirm_delete(self):

        self.click(self.YES_DELETE_BUTTON)
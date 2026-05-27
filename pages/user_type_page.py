import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UserTypePage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    USER_TYPE_NAME = (
        By.XPATH,
        "//label[contains(normalize-space(),'User Type Name')]/following::input[1]"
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

    BODY = (
        By.XPATH,
        "//body"
    )

    def __init__(self, driver, timeout=25):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def scroll(self, locator):
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )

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
            self.driver.execute_script(
                "arguments[0].click();",
                element
            )

        time.sleep(1.2)

    def enter_text(self, locator, value):
        element = self.scroll(locator)

        input_type = element.get_attribute("type")

        assert input_type != "file", (
            f"Wrong locator used. Tried to enter text into file input. Value: {value}"
        )

        try:
            element.clear()
        except Exception:
            self.driver.execute_script("arguments[0].value='';", element)

        element.send_keys(str(value))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('keyup', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
            """,
            element
        )

        time.sleep(0.8)

    def enter_user_type_name(self, value):
        self.enter_text(self.USER_TYPE_NAME, value)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def click_update(self):
        self.click(self.UPDATE_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def click_edit_for_exact_row(self, expected_values):
        rows = self.driver.find_elements(By.XPATH, "//table//tbody//tr")

        expected_values = [
            str(value).lower().strip()
            for value in expected_values
        ]

        matching_row = None

        for row in rows:
            row_text = " ".join(row.text.lower().split())

            if all(value in row_text for value in expected_values):
                matching_row = row
                break

        if matching_row:
            action_cell = matching_row.find_element(By.XPATH, ".//td[last()]")

            edit_locators = [
                ".//*[contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'edit')]",
                ".//*[contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'pencil')]",
                ".//*[contains(translate(@title,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'edit')]",
                ".//*[contains(translate(@aria-label,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'edit')]",
                ".//*[normalize-space()='edit']",
                ".//button[1]",
                ".//a[1]",
                ".//*[self::button or self::a or self::i or self::mat-icon or local-name()='svg'][1]"
            ]

            for edit_locator in edit_locators:
                try:
                    edit_buttons = action_cell.find_elements(
                        By.XPATH,
                        edit_locator
                    )

                    for edit_button in edit_buttons:
                        try:
                            if edit_button.is_displayed():
                                self.driver.execute_script(
                                    "arguments[0].scrollIntoView({block:'center'});",
                                    edit_button
                                )

                                try:
                                    edit_button.click()
                                except Exception:
                                    self.driver.execute_script(
                                        "arguments[0].click();",
                                        edit_button
                                    )

                                time.sleep(1.5)
                                return True

                        except StaleElementReferenceException:
                            continue
                        except Exception:
                            continue

                except Exception:
                    continue

        table_text = ""

        try:
            table_text = self.driver.find_element(By.XPATH, "//table//tbody").text
        except Exception:
            table_text = self.driver.find_element(By.XPATH, "//body").text

        raise AssertionError(
            f"Edit button was not found for exact user type row. "
            f"Expected values: {expected_values}. "
            f"Actual table/page text: {table_text}"
        )

    def click_delete_for_exact_row(self, expected_values):
        expected_values = [
            str(value).lower().strip()
            for value in expected_values
        ]

        end_time = time.time() + 35

        while time.time() < end_time:
            try:
                rows = self.driver.find_elements(By.XPATH, "//table//tbody//tr")

                for row in rows:
                    row_text = " ".join(row.text.lower().split())

                    if all(value in row_text for value in expected_values):
                        action_cell = row.find_element(By.XPATH, ".//td[last()]")

                        delete_icons = action_cell.find_elements(
                            By.XPATH,
                            ".//*[contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'trash') "
                            "or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'delete') "
                            "or contains(translate(@title,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'delete') "
                            "or contains(translate(@aria-label,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'delete') "
                            "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'delete')]"
                        )

                        for delete_icon in delete_icons:
                            try:
                                if delete_icon.is_displayed():
                                    delete_button = self.driver.execute_script(
                                        """
                                        let element = arguments[0];

                                        while (element) {
                                            if (
                                                element.tagName &&
                                                (
                                                    element.tagName.toLowerCase() === 'button' ||
                                                    element.tagName.toLowerCase() === 'a'
                                                )
                                            ) {
                                                return element;
                                            }

                                            element = element.parentElement;
                                        }

                                        return arguments[0];
                                        """,
                                        delete_icon
                                    )

                                    self.driver.execute_script(
                                        "arguments[0].scrollIntoView({block:'center'});",
                                        delete_button
                                    )

                                    time.sleep(0.8)

                                    try:
                                        delete_button.click()
                                    except Exception:
                                        self.driver.execute_script(
                                            "arguments[0].click();",
                                            delete_button
                                        )

                                    time.sleep(1.5)
                                    return True

                            except StaleElementReferenceException:
                                continue
                            except Exception:
                                continue

                        clickable_items = action_cell.find_elements(
                            By.XPATH,
                            ".//*[self::button or self::a or self::i or self::mat-icon or local-name()='svg']"
                        )

                        if len(clickable_items) > 0:
                            delete_button = clickable_items[-1]

                            self.driver.execute_script(
                                "arguments[0].scrollIntoView({block:'center'});",
                                delete_button
                            )

                            time.sleep(0.8)

                            try:
                                delete_button.click()
                            except Exception:
                                self.driver.execute_script(
                                    "arguments[0].click();",
                                    delete_button
                                )

                            time.sleep(1.5)
                            return True

            except StaleElementReferenceException:
                pass
            except Exception:
                pass

            time.sleep(1)

        table_text = ""

        try:
            table_text = self.driver.find_element(By.XPATH, "//table//tbody").text
        except Exception:
            table_text = self.driver.find_element(By.XPATH, "//body").text

        raise AssertionError(
            f"Delete button was not clicked for exact user type row. "
            f"Expected values: {expected_values}. "
            f"Actual table/page text: {table_text}"
        )

    def confirm_delete_if_present(self):
        confirm_xpaths = [
            "//button[normalize-space()='Yes, delete It!']",
            "//button[normalize-space()='Yes, delete it!']",
            "//button[normalize-space()='Yes, Delete It!']",
            "//button[normalize-space()='Yes, delete!']",
            "//button[normalize-space()='Yes']",
            "//button[contains(normalize-space(),'Yes')]",
            "//button[contains(normalize-space(),'delete')]",
            "//button[contains(normalize-space(),'Delete')]",
            "//button[contains(normalize-space(),'OK')]",
            "//button[contains(normalize-space(),'Ok')]"
        ]

        for xpath in confirm_xpaths:
            try:
                confirm_button = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )

                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});",
                    confirm_button
                )

                try:
                    WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, xpath))
                    )
                    confirm_button.click()
                except Exception:
                    self.driver.execute_script(
                        "arguments[0].click();",
                        confirm_button
                    )

                time.sleep(2)
                return True

            except Exception:
                continue

        modal_text = ""

        try:
            modal_text = self.driver.find_element(By.XPATH, "//body").text
        except Exception:
            modal_text = "Unable to read page text."

        raise AssertionError(
            "Confirmation button was not clicked. "
            "Expected button like 'Yes, delete It!' but no matching clickable button was found.\n"
            f"Actual page text:\n{modal_text}"
        )

    def confirm_update_if_present(self):
        confirm_xpaths = [
            "//button[normalize-space()='Yes, save it!']",
            "//button[normalize-space()='Yes, Save It!']",
            "//button[normalize-space()='Yes, update it!']",
            "//button[normalize-space()='Yes, Update It!']",
            "//button[normalize-space()='Yes']",
            "//button[contains(normalize-space(),'save')]",
            "//button[contains(normalize-space(),'Save')]",
            "//button[contains(normalize-space(),'update')]",
            "//button[contains(normalize-space(),'Update')]",
            "//button[contains(normalize-space(),'OK')]",
            "//button[contains(normalize-space(),'Ok')]"
        ]

        for xpath in confirm_xpaths:
            try:
                confirm_button = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )

                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});",
                    confirm_button
                )

                try:
                    WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, xpath))
                    )
                    confirm_button.click()
                except Exception:
                    self.driver.execute_script(
                        "arguments[0].click();",
                        confirm_button
                    )

                time.sleep(2)
                return True

            except Exception:
                continue

        return False

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
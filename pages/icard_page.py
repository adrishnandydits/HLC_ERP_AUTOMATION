import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class IcardPage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    STUDENT_TAB = (
        By.XPATH,
        "//button[normalize-space()='Student']"
        "|//a[normalize-space()='Student']"
    )

    STAFF_TAB = (
        By.XPATH,
        "//button[normalize-space()='Staff']"
        "|//a[normalize-space()='Staff']"
    )

    SEARCH_INPUT = (
        By.XPATH,
        "//input[@placeholder='Search Or Filter' or @placeholder='Search']"
    )

    GENERATE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Generate']"
    )

    ICARD_MODAL_TITLE = (
        By.XPATH,
        "//*[normalize-space()='Icard']"
    )

    ICARD_MODAL_BODY = (
        By.XPATH,
        "//*[normalize-space()='Icard']/following::*[contains(text(),'Student Name') or contains(text(),'Staff Name') or contains(text(),'Identity No.')][1]"
    )

    CLOSE_MODAL_BUTTON = (
        By.XPATH,
        "//*[normalize-space()='Icard']/following::button[1]"
    )

    TABLE_ROWS = (
        By.XPATH,
        "//table//tbody//tr"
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

    def click_visible_element(self, locator, element_name="element", timeout=35):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                elements = self.driver.find_elements(*locator)

                for element in elements:
                    try:
                        if element.is_displayed():
                            self.driver.execute_script(
                                "arguments[0].scrollIntoView({block:'center'});",
                                element
                            )

                            try:
                                element.click()
                            except Exception:
                                self.driver.execute_script(
                                    "arguments[0].click();",
                                    element
                                )

                            time.sleep(1.2)
                            return True

                    except StaleElementReferenceException:
                        continue
                    except Exception:
                        continue

            except Exception:
                pass

            time.sleep(1)

        page_text = ""

        try:
            page_text = self.driver.find_element(By.XPATH, "//body").text
        except Exception:
            page_text = "Unable to read page text."

        raise AssertionError(
            f"\n{element_name} Click Failed\n"
            "-----------------------------\n"
            f"Expected Result : {element_name} should be visible and clickable.\n"
            f"Actual Result   : {element_name} was not found/clicked.\n\n"
            f"Actual Page Text:\n{page_text}"
        )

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

    def click_student_tab(self):
        self.click_visible_element(
            self.STUDENT_TAB,
            element_name="Student Tab",
            timeout=35
        )

    def click_staff_tab(self):
        self.click_visible_element(
            self.STAFF_TAB,
            element_name="Staff Tab",
            timeout=35
        )

    def search(self, value):
        self.enter_text(self.SEARCH_INPUT, value)

    def wait_for_table_rows(self, timeout=35):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                rows = self.driver.find_elements(*self.TABLE_ROWS)

                visible_rows = [
                    row
                    for row in rows
                    if row.is_displayed() and row.text.strip()
                ]

                if len(visible_rows) > 0:
                    return True

                body_text = " ".join(
                    self.driver.find_element(By.XPATH, "//body").text.lower().split()
                )

                assert "no data" not in body_text, (
                    "No data found in Icard table."
                )

            except StaleElementReferenceException:
                pass
            except Exception:
                pass

            time.sleep(1)

        page_text = ""

        try:
            page_text = self.driver.find_element(By.XPATH, "//body").text
        except Exception:
            page_text = "Unable to read page text."

        raise AssertionError(
            "\nIcard Table Load Failed\n"
            "-----------------------\n"
            "Expected Result : Icard table should display student/staff records.\n"
            "Actual Result   : No table row was found after waiting.\n\n"
            f"Actual Page Text:\n{page_text}"
        )

    def click_first_generate_button(self):
        self.click_visible_element(
            self.GENERATE_BUTTON,
            element_name="Generate Button",
            timeout=35
        )

    def wait_for_icard_modal(self, timeout=35):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                title_elements = self.driver.find_elements(*self.ICARD_MODAL_TITLE)

                for title_element in title_elements:
                    try:
                        if title_element.is_displayed():
                            body_text = " ".join(
                                self.driver.find_element(By.XPATH, "//body").text.split()
                            )

                            assert "Icard" in body_text, (
                                "Icard modal title was not found."
                            )

                            assert (
                                "Student Name" in body_text
                                or "Staff Name" in body_text
                                or "Identity No." in body_text
                                or "Date of Birth" in body_text
                            ), (
                                f"Icard modal opened but card details were not found. "
                                f"Actual page text: {body_text}"
                            )

                            return True

                    except StaleElementReferenceException:
                        continue
                    except Exception:
                        continue

            except Exception:
                pass

            time.sleep(1)

        page_text = ""

        try:
            page_text = self.driver.find_element(By.XPATH, "//body").text
        except Exception:
            page_text = "Unable to read page text."

        raise AssertionError(
            "\nIcard Modal Open Failed\n"
            "-----------------------\n"
            "Expected Result : Icard modal should open after clicking Generate button.\n"
            "Actual Result   : Icard modal did not open.\n\n"
            f"Actual Page Text:\n{page_text}"
        )

    def close_icard_modal(self):
        close_xpaths = [
            "//*[normalize-space()='Icard']/following::button[1]",
            "//button[contains(@class,'close')]",
            "//button[contains(@class,'btn-close')]",
            "//button[@aria-label='Close']",
            "//button[contains(@aria-label,'close')]",
            "//button[contains(@aria-label,'Close')]",
            "//*[normalize-space()='Icard']/following::*[self::button or self::span or self::i][1]"
        ]

        for xpath in close_xpaths:
            try:
                close_button = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )

                if close_button.is_displayed():
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block:'center'});",
                        close_button
                    )

                    try:
                        close_button.click()
                    except Exception:
                        self.driver.execute_script(
                            "arguments[0].click();",
                            close_button
                        )

                    time.sleep(1.5)
                    return True

            except Exception:
                continue

        page_text = ""

        try:
            page_text = self.driver.find_element(By.XPATH, "//body").text
        except Exception:
            page_text = "Unable to read page text."

        raise AssertionError(
            "Icard modal close button was not clicked. "
            f"Actual page text:\n{page_text}"
        )

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
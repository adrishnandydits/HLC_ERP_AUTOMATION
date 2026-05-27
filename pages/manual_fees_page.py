import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class ManualFeesPage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    ADD_MANUAL_FEES_TAB = (
        By.XPATH,
        "//button[contains(normalize-space(),'Add Manual Fees')] | "
        "//a[contains(normalize-space(),'Add Manual Fees')]"
    )

    SHOW_MANUAL_FEES_TAB = (
        By.XPATH,
        "//button[contains(normalize-space(),'Show Manual Fees')] | "
        "//a[contains(normalize-space(),'Show Manual Fees')]"
    )

    COURSE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
    )

    SEMESTER = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Semester')]/following::select[1]"
    )

    STUDENT_DROPDOWN = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Student')]/following::*[contains(@class,'ng-select')][1]"
    )

    STUDENT_INPUT = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Student')]/following::input[1]"
    )

    DATE_OF_PAYMENT = (
        By.XPATH,
        "//label[contains(normalize-space(),'Date of Payment')]/following::input[1]"
    )

    AMOUNT = (
        By.XPATH,
        "//label[contains(normalize-space(),'Amount')]/following::input[1]"
    )

    UPLOAD_SLIP = (
        By.XPATH,
        "//label[contains(normalize-space(),'Upload Slip')]/following::input[@type='file'][1]"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )

    FROM_DATE = (
        By.XPATH,
        "//label[contains(normalize-space(),'From Date')]/following::input[1]"
    )

    TO_DATE = (
        By.XPATH,
        "//label[contains(normalize-space(),'To Date')]/following::input[1]"
    )

    SHOW_SUBMIT_BUTTON = (
        By.XPATH,
        "//label[contains(normalize-space(),'To Date')]/following::button[normalize-space()='Submit'][1]"
    )

    RESULT_TABLE = (
        By.XPATH,
        "//table"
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

        input_type = element.get_attribute("type")

        assert input_type != "file", (
            f"Wrong locator used. Tried to enter text into file input. "
            f"Value: {text}"
        )

        element.clear()
        element.send_keys(str(text))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('keyup', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
            """,
            element
        )

        time.sleep(0.7)

    def enter_date(self, locator, date_value):
        element = self.scroll(locator)

        converted_date = date_value

        if isinstance(date_value, str) and len(date_value.split("-")) == 3:
            first, second, third = date_value.split("-")

            if len(first) == 2 and len(second) == 2 and len(third) == 4:
                converted_date = f"{third}-{second}-{first}"

        input_type = element.get_attribute("type")

        if input_type == "date":
            self.driver.execute_script(
                """
                arguments[0].value = arguments[1];

                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
                """,
                element,
                converted_date
            )
        else:
            element.clear()
            element.send_keys(date_value)

            self.driver.execute_script(
                """
                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
                """,
                element
            )

        time.sleep(0.8)

    def scroll_page_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.8)

    def scroll_page_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(0.8)

    def select_by_visible_text(self, locator, visible_text):
        element = self.scroll(locator)

        try:
            Select(element).select_by_visible_text(visible_text)
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

            option = (
                By.XPATH,
                f"//option[contains(normalize-space(),'{visible_text}')]"
            )

            option_element = self.wait.until(
                EC.element_to_be_clickable(option)
            )

            option_element.click()

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
            """,
            element
        )

        time.sleep(1.5)

    def select_first_valid_option(self, locator, field_name, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.scroll(locator)
                select = Select(element)

                valid_options = [
                    option
                    for option in select.options
                    if option.text.strip()
                    and option.text.strip().lower() not in [
                        "select",
                        "--select--",
                        "-select-",
                        "select course",
                        "select semester"
                    ]
                ]

                if len(valid_options) > 0:
                    selected_text = valid_options[0].text.strip()
                    select.select_by_visible_text(selected_text)

                    self.driver.execute_script(
                        """
                        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                        arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                        arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
                        """,
                        element
                    )

                    time.sleep(1.5)
                    return selected_text

            except StaleElementReferenceException:
                pass

            time.sleep(1)

        raise AssertionError(
            f"No valid {field_name} option found after waiting {timeout} seconds."
        )

    def wait_for_dropdown_options(self, locator, field_name, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.scroll(locator)
                select = Select(element)

                valid_options = [
                    option.text.strip()
                    for option in select.options
                    if option.text.strip()
                    and option.text.strip().lower() not in [
                        "select",
                        "--select--",
                        "-select-",
                        f"select {field_name.lower()}"
                    ]
                ]

                if len(valid_options) > 0:
                    return True

            except StaleElementReferenceException:
                pass

            time.sleep(1)

        raise AssertionError(
            f"{field_name} dropdown options did not load."
        )

    def select_course(self):
        try:
            self.select_by_visible_text(self.COURSE, "5-year B.A.LL.B")
            return "5-year B.A.LL.B"
        except Exception:
            return self.select_first_valid_option(
                self.COURSE,
                "course",
                timeout=25
            )

    def select_semester(self):
        self.wait_for_dropdown_options(self.SEMESTER, "semester", timeout=25)

        try:
            self.select_by_visible_text(self.SEMESTER, "Sem 1")
            return "Sem 1"
        except Exception:
            return self.select_first_valid_option(
                self.SEMESTER,
                "semester",
                timeout=25
            )

    def wait_for_student_options(self, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                dropdown = self.scroll(self.STUDENT_DROPDOWN)

                try:
                    dropdown.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", dropdown)

                time.sleep(1)

                ng_options = self.driver.find_elements(
                    By.XPATH,
                    "//*[contains(@class,'ng-option') and not(contains(@class,'disabled'))]"
                )

                visible_options = [
                    option
                    for option in ng_options
                    if option.is_displayed() and option.text.strip()
                ]

                if len(visible_options) > 0:
                    return True

            except StaleElementReferenceException:
                pass
            except Exception:
                pass

            time.sleep(1)

        raise AssertionError(
            "Student options did not load after selecting course and semester."
        )

    def select_student(self):
        self.wait_for_student_options(timeout=25)

        dropdown = self.scroll(self.STUDENT_DROPDOWN)

        try:
            dropdown.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", dropdown)

        time.sleep(1)

        ng_options = self.driver.find_elements(
            By.XPATH,
            "//*[contains(@class,'ng-option') and not(contains(@class,'disabled'))]"
        )

        visible_options = [
            option
            for option in ng_options
            if option.is_displayed() and option.text.strip()
        ]

        assert len(visible_options) > 0, "No visible student option found."

        selected_student = " ".join(visible_options[0].text.split())

        try:
            visible_options[0].click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", visible_options[0])

        time.sleep(1.5)
        return selected_student

    def enter_date_of_payment(self, value):
        self.enter_date(self.DATE_OF_PAYMENT, value)

    def enter_amount(self, value):
        self.enter_text(self.AMOUNT, value)

    def upload_slip(self, file_path):
        element = self.scroll(self.UPLOAD_SLIP)
        element.send_keys(file_path)
        time.sleep(1)

    def click_add_manual_fees_tab(self):
        self.click(self.ADD_MANUAL_FEES_TAB)

    def click_show_manual_fees_tab(self):
        self.click(self.SHOW_MANUAL_FEES_TAB)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def enter_from_date(self, value):
        self.enter_date(self.FROM_DATE, value)

    def enter_to_date(self, value):
        self.enter_date(self.TO_DATE, value)

    def click_show_submit(self):
        self.click(self.SHOW_SUBMIT_BUTTON)

    def get_table_rows(self):
        return self.driver.find_elements(By.XPATH, "//table//tbody//tr")

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
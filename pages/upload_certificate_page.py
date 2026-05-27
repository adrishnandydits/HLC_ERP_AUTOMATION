# import time
#
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait, Select
# from selenium.webdriver.support import expected_conditions as EC
#
#
# class UploadCertificatePage:
#     EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
#     PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
#     LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")
#
#     COURSE = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
#     )
#
#     SEMESTER = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Select Semester')]/following::select[1]"
#     )
#
#     CERTIFICATE_TYPE = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Select Certificate Type')]/following::select[1]"
#     )
#
#     SUBMIT_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Submit']"
#     )
#
#     CERTIFICATE_TABLE = (
#         By.XPATH,
#         "//table"
#     )
#
#     SEARCH_OR_FILTER = (
#         By.XPATH,
#         "//input[contains(@placeholder,'Search') or contains(@placeholder,'Filter')]"
#     )
#
#     DOWNLOAD_BUTTONS = (
#         By.XPATH,
#         "//*[local-name()='svg' or self::i or self::button or self::mat-icon][contains(@class,'download') or contains(@class,'cloud') or contains(@class,'fa-download')]"
#     )
#
#     def __init__(self, driver, timeout=20):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, timeout)
#
#     def scroll(self, locator):
#         element = self.wait.until(EC.presence_of_element_located(locator))
#
#         self.driver.execute_script(
#             "arguments[0].scrollIntoView({block:'center'});",
#             element
#         )
#
#         time.sleep(0.5)
#         return element
#
#     def click(self, locator):
#         element = self.scroll(locator)
#
#         try:
#             self.wait.until(EC.element_to_be_clickable(locator))
#             element.click()
#         except Exception:
#             self.driver.execute_script("arguments[0].click();", element)
#
#         time.sleep(1.2)
#
#     def enter_text(self, locator, text):
#         element = self.scroll(locator)
#         element.clear()
#         element.send_keys(text)
#         time.sleep(0.7)
#
#     def select_by_visible_text(self, locator, visible_text):
#         element = self.scroll(locator)
#
#         try:
#             Select(element).select_by_visible_text(visible_text)
#         except Exception:
#             self.driver.execute_script("arguments[0].click();", element)
#
#             option = (
#                 By.XPATH,
#                 f"//option[contains(normalize-space(),'{visible_text}')]"
#             )
#
#             option_element = self.wait.until(
#                 EC.element_to_be_clickable(option)
#             )
#
#             option_element.click()
#
#         self.driver.execute_script(
#             """
#             arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
#             arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
#             arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
#             """,
#             element
#         )
#
#         time.sleep(1.5)
#
#     def select_first_valid_option(self, locator, field_name, timeout=25):
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             element = self.scroll(locator)
#             select = Select(element)
#
#             valid_options = [
#                 option
#                 for option in select.options
#                 if option.text.strip()
#                 and option.text.strip().lower() not in [
#                     "select",
#                     "select course",
#                     "select semester",
#                     "select certificate type"
#                 ]
#             ]
#
#             if len(valid_options) > 0:
#                 selected_text = valid_options[0].text.strip()
#                 select.select_by_visible_text(selected_text)
#
#                 self.driver.execute_script(
#                     """
#                     arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
#                     arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
#                     arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
#                     """,
#                     element
#                 )
#
#                 time.sleep(1.5)
#                 return selected_text
#
#             time.sleep(1)
#
#         raise AssertionError(
#             f"No valid {field_name} option found after waiting {timeout} seconds."
#         )
#
#     def wait_for_semester_options(self, timeout=25):
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             element = self.scroll(self.SEMESTER)
#             select = Select(element)
#
#             valid_options = [
#                 option.text.strip()
#                 for option in select.options
#                 if option.text.strip()
#                 and option.text.strip().lower() not in [
#                     "select",
#                     "select semester"
#                 ]
#             ]
#
#             if len(valid_options) > 0:
#                 return True
#
#             time.sleep(1)
#
#         raise AssertionError(
#             "Semester dropdown options did not load after selecting course."
#         )
#
#     def wait_for_certificate_type_options(self, timeout=25):
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             element = self.scroll(self.CERTIFICATE_TYPE)
#             select = Select(element)
#
#             valid_options = [
#                 option.text.strip()
#                 for option in select.options
#                 if option.text.strip()
#                 and option.text.strip().lower() not in [
#                     "select",
#                     "select certificate type"
#                 ]
#             ]
#
#             if len(valid_options) > 0:
#                 return True
#
#             time.sleep(1)
#
#         raise AssertionError(
#             "Certificate Type dropdown options did not load."
#         )
#
#     def scroll_table_to_right(self):
#         self.driver.execute_script(
#             """
#             const elements = document.querySelectorAll('*');
#
#             for (const el of elements) {
#                 if (el.scrollWidth > el.clientWidth) {
#                     el.scrollLeft = el.scrollWidth;
#                 }
#             }
#             """
#         )
#
#         time.sleep(1)
#
#     def get_exact_row_by_values(self, expected_values):
#         expected_values = [
#             str(value).lower().strip()
#             for value in expected_values
#         ]
#
#         rows = self.driver.find_elements(By.XPATH, "//table//tbody//tr")
#
#         for row in rows:
#             row_text = " ".join(row.text.lower().split())
#
#             if all(value in row_text for value in expected_values):
#                 return row
#
#         table_text = ""
#
#         try:
#             table_text = self.driver.find_element(By.XPATH, "//table//tbody").text
#         except Exception:
#             table_text = ""
#
#         raise AssertionError(
#             f"Exact upload certificate row not found. "
#             f"Expected values: {expected_values}. "
#             f"Actual table text: {table_text}"
#         )
#
#     # def click_download_for_exact_row(self, expected_values):
#     #     self.scroll_table_to_right()
#     #
#     #     row = self.get_exact_row_by_values(expected_values)
#     #
#     #     download_button = row.find_element(
#     #         By.XPATH,
#     #         "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[1]"
#     #     )
#     #
#     #     self.driver.execute_script(
#     #         "arguments[0].scrollIntoView({block:'center'});",
#     #         download_button
#     #     )
#     #
#     #     try:
#     #         download_button.click()
#     #     except Exception:
#     #         self.driver.execute_script("arguments[0].click();", download_button)
#     #
#     #     time.sleep(1.5)
#
#     def click_download_for_exact_row(self, expected_values):
#         self.scroll_table_to_right()
#
#         row = self.get_exact_row_by_values(expected_values)
#
#         download_button = row.find_element(
#             By.XPATH,
#             "//tbody/tr[1]/td[6]/a[1]/mat-icon[1]"
#         )
#
#         self.driver.execute_script(
#             "arguments[0].scrollIntoView({block:'center'});",
#             download_button
#         )
#
#         time.sleep(1)
#
#         try:
#             download_button.click()
#         except Exception:
#             self.driver.execute_script(
#                 "arguments[0].click();",
#                 download_button
#             )
#
#         time.sleep(2)
#
#     def login(self, email, password):
#         self.enter_text(self.EMAIL, email)
#         self.enter_text(self.PASSWORD, password)
#         self.click(self.LOGIN_BUTTON)
#
#     def select_course(self):
#         self.select_by_visible_text(self.COURSE, "5-year B.A.LL.B")
#         time.sleep(2)
#         return "5-year B.A.LL.B"
#
#     def select_semester(self):
#         self.wait_for_semester_options(timeout=25)
#         self.select_by_visible_text(self.SEMESTER, "Sem 1")
#         time.sleep(2)
#         return "Sem 1"
#
#     def select_certificate_type(self):
#         self.wait_for_certificate_type_options(timeout=25)
#
#         try:
#             self.select_by_visible_text(self.CERTIFICATE_TYPE, "Certificate")
#             return "Certificate"
#         except Exception:
#             return self.select_first_valid_option(
#                 self.CERTIFICATE_TYPE,
#                 "certificate type",
#                 timeout=25
#             )
#
#     def click_submit(self):
#         self.click(self.SUBMIT_BUTTON)
#
#     def enter_search_or_filter(self, value):
#         self.enter_text(self.SEARCH_OR_FILTER, value)
#
#     def wait_for_certificate_table(self):
#         self.wait.until(EC.presence_of_element_located(self.CERTIFICATE_TABLE))
#         time.sleep(1)
#
#     def get_table_rows(self):
#         return self.driver.find_elements(By.XPATH, "//table//tbody//tr")


import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class UploadCertificatePage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    COURSE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
    )

    SEMESTER = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Semester')]/following::select[1]"
    )

    CERTIFICATE_TYPE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Certificate Type')]/following::select[1]"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )

    CERTIFICATE_TABLE = (
        By.XPATH,
        "//table"
    )

    SEARCH_OR_FILTER = (
        By.XPATH,
        "//input[contains(@placeholder,'Search') or contains(@placeholder,'Filter')]"
    )

    DOWNLOAD_BUTTONS = (
        By.XPATH,
        "//*[local-name()='svg' or self::i or self::button or self::mat-icon]"
    )

    FILE_UPLOAD_INPUT = (
        By.XPATH,
        "//input[@type='file']"
    )

    SUCCESS_MESSAGE = (
        By.XPATH,
        "//*[contains(text(),'success') "
        "or contains(text(),'uploaded') "
        "or contains(text(),'Successfully')]"
    )

    def __init__(self, driver, timeout=20):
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
            self.wait.until(
                EC.element_to_be_clickable(locator)
            )

            element.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                element
            )

        time.sleep(1.2)

    def enter_text(self, locator, text):
        element = self.scroll(locator)

        element.clear()
        element.send_keys(text)

        time.sleep(0.7)

    def select_by_visible_text(self, locator, visible_text):
        element = self.scroll(locator)

        try:
            Select(element).select_by_visible_text(visible_text)

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                element
            )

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
            element = self.scroll(locator)

            select = Select(element)

            valid_options = [
                option
                for option in select.options
                if option.text.strip()
                and option.text.strip().lower() not in [
                    "select",
                    "select course",
                    "select semester",
                    "select certificate type"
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

            time.sleep(1)

        raise AssertionError(
            f"No valid {field_name} option found after waiting {timeout} seconds."
        )

    def wait_for_semester_options(self, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            element = self.scroll(self.SEMESTER)

            select = Select(element)

            valid_options = [
                option.text.strip()
                for option in select.options
                if option.text.strip()
                and option.text.strip().lower() not in [
                    "select",
                    "select semester"
                ]
            ]

            if len(valid_options) > 0:
                return True

            time.sleep(1)

        raise AssertionError(
            "Semester dropdown options did not load after selecting course."
        )

    def wait_for_certificate_type_options(self, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            element = self.scroll(self.CERTIFICATE_TYPE)

            select = Select(element)

            valid_options = [
                option.text.strip()
                for option in select.options
                if option.text.strip()
                and option.text.strip().lower() not in [
                    "select",
                    "select certificate type"
                ]
            ]

            if len(valid_options) > 0:
                return True

            time.sleep(1)

        raise AssertionError(
            "Certificate Type dropdown options did not load."
        )

    def scroll_table_to_right(self):
        self.driver.execute_script(
            """
            const elements = document.querySelectorAll('*');

            for (const el of elements) {
                if (el.scrollWidth > el.clientWidth) {
                    el.scrollLeft = el.scrollWidth;
                }
            }
            """
        )

        time.sleep(1)

    def get_exact_row_by_values(self, expected_values):
        expected_values = [
            str(value).lower().strip()
            for value in expected_values
        ]

        rows = self.driver.find_elements(
            By.XPATH,
            "//table//tbody//tr"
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

        table_text = ""

        try:
            table_text = self.driver.find_element(
                By.XPATH,
                "//table//tbody"
            ).text

        except Exception:
            table_text = ""

        raise AssertionError(
            f"Exact upload certificate row not found. "
            f"Expected values: {expected_values}. "
            f"Actual table text: {table_text}"
        )

    def upload_certificate_for_exact_row(
            self,
            expected_values,
            file_path
    ):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(expected_values)

        upload_icon = row.find_element(
            By.XPATH,
            ".//*[local-name()='svg' or self::mat-icon]"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            upload_icon
        )

        time.sleep(1)

        try:
            upload_icon.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                upload_icon
            )

        time.sleep(2)

        file_input = self.wait.until(
            EC.presence_of_element_located(
                self.FILE_UPLOAD_INPUT
            )
        )

        file_input.send_keys(file_path)

        time.sleep(3)

    def verify_upload_success(self):
        success_messages = self.driver.find_elements(
            *self.SUCCESS_MESSAGE
        )

        visible_messages = [
            msg.text.strip()
            for msg in success_messages
            if msg.is_displayed() and msg.text.strip()
        ]

        assert len(visible_messages) > 0, (
            "Upload success message not found after uploading certificate."
        )

        return visible_messages

    def verify_row_status_updated(self, expected_values):
        row = self.get_exact_row_by_values(expected_values)

        row_text = row.text.lower()

        expected_statuses = [
            "uploaded",
            "active",
            "success"
        ]

        assert any(
            status in row_text
            for status in expected_statuses
        ), (
            f"Certificate upload status not updated. "
            f"Actual row text: {row.text}"
        )

        return True

    def click_download_for_exact_row(self, expected_values):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(expected_values)

        download_button = row.find_element(
            By.XPATH,
            "//tbody/tr[1]/td[6]/a[1]/mat-icon[2]"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            download_button
        )

        time.sleep(1)

        try:
            download_button.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                download_button
            )

        time.sleep(2)

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def select_course(self):
        self.select_by_visible_text(
            self.COURSE,
            "5-year B.A.LL.B"
        )

        time.sleep(2)

        return "5-year B.A.LL.B"

    def select_semester(self):
        self.wait_for_semester_options(timeout=25)

        self.select_by_visible_text(
            self.SEMESTER,
            "Sem 1"
        )

        time.sleep(2)

        return "Sem 1"

    def select_certificate_type(self):
        self.wait_for_certificate_type_options(timeout=25)

        try:
            self.select_by_visible_text(
                self.CERTIFICATE_TYPE,
                "Certificate"
            )

            return "Certificate"

        except Exception:
            return self.select_first_valid_option(
                self.CERTIFICATE_TYPE,
                "certificate type",
                timeout=25
            )

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def enter_search_or_filter(self, value):
        self.enter_text(
            self.SEARCH_OR_FILTER,
            value
        )

    def wait_for_certificate_table(self):
        self.wait.until(
            EC.presence_of_element_located(
                self.CERTIFICATE_TABLE
            )
        )

        time.sleep(1)

    def get_table_rows(self):
        return self.driver.find_elements(
            By.XPATH,
            "//table//tbody//tr"
        )
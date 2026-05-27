# # pages/fees_structure_page.py
#
# import time
#
# from selenium.common.exceptions import StaleElementReferenceException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait, Select
# from selenium.webdriver.support import expected_conditions as EC
#
#
# class FeesStructurePage:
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
#         "//label[contains(normalize-space(),'Semester')]/following::select[1]"
#     )
#
#     LAST_DATE = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Last Date')]/following::input[1]"
#     )
#
#     FEES_TYPE = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Fees Type')]/following::select[1]"
#     )
#
#     AMOUNT = (
#         By.XPATH,
#         "//label[contains(normalize-space(),'Amount')]/following::input[1]"
#     )
#
#     ADD_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Add']"
#     )
#
#     SAVE_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Save']"
#     )
#
#     UPDATE_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Update']"
#     )
#
#     CANCEL_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Cancel']"
#     )
#
#     SHOW_COURSE = (
#         By.XPATH,
#         "(//select[@formcontrolname='course_id'])[2]"
#     )
#
#     SEARCH_BUTTON = (
#         By.XPATH,
#         "//button[normalize-space()='Search']"
#     )
#
#     RESULT_TABLE = (
#         By.XPATH,
#         "//table"
#     )
#
#     def __init__(self, driver, timeout=20):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, timeout)
#
#     def normalize_text(self, text):
#         return " ".join(str(text).lower().split()).strip()
#
#     def scroll(self, locator):
#         element = self.wait.until(
#             EC.presence_of_element_located(locator)
#         )
#
#         self.driver.execute_script(
#             "arguments[0].scrollIntoView({block:'center'});",
#             element
#         )
#
#         time.sleep(0.5)
#
#         return element
#
#     def click(self, locator):
#         element = self.scroll(locator)
#
#         try:
#             self.wait.until(
#                 EC.element_to_be_clickable(locator)
#             )
#
#             element.click()
#
#         except Exception:
#             self.driver.execute_script(
#                 "arguments[0].click();",
#                 element
#             )
#
#         time.sleep(1)
#
#     def enter_text(self, locator, text):
#         element = self.scroll(locator)
#
#         element.clear()
#         element.send_keys(str(text))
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
#         time.sleep(0.7)
#
#     def enter_date(self, locator, date_value):
#         element = self.scroll(locator)
#
#         converted_date = date_value
#
#         if isinstance(date_value, str) and len(date_value.split("-")) == 3:
#             first, second, third = date_value.split("-")
#
#             if len(first) == 2 and len(second) == 2 and len(third) == 4:
#                 converted_date = f"{third}-{second}-{first}"
#
#         input_type = element.get_attribute("type")
#
#         if input_type == "date":
#             self.driver.execute_script(
#                 """
#                 arguments[0].value = arguments[1];
#
#                 arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
#                 arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
#                 arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
#                 """,
#                 element,
#                 converted_date
#             )
#
#         else:
#             element.clear()
#             element.send_keys(date_value)
#
#         time.sleep(1)
#
#     def scroll_page_top(self):
#         self.driver.execute_script(
#             "window.scrollTo(0, 0);"
#         )
#
#         time.sleep(1)
#
#     def scroll_page_bottom(self):
#         self.driver.execute_script(
#             "window.scrollTo(0, document.body.scrollHeight);"
#         )
#
#         time.sleep(1)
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
#     def select_by_visible_text(self, locator, visible_text):
#         element = self.scroll(locator)
#
#         Select(element).select_by_visible_text(visible_text)
#
#         self.driver.execute_script(
#             """
#             arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
#             """,
#             element
#         )
#
#         time.sleep(1)
#
#     def wait_for_dropdown_options(self, locator, field_name, timeout=25):
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             try:
#                 element = self.scroll(locator)
#
#                 select = Select(element)
#
#                 valid_options = [
#                     option.text.strip()
#                     for option in select.options
#                     if option.text.strip()
#                     and option.text.strip().lower() not in [
#                         "select",
#                         "--select--",
#                         "-select-",
#                         f"select {field_name.lower()}"
#                     ]
#                 ]
#
#                 if len(valid_options) > 0:
#                     return True
#
#             except StaleElementReferenceException:
#                 pass
#
#             time.sleep(1)
#
#         raise AssertionError(
#             f"{field_name} dropdown options did not load."
#         )
#
#     def select_first_valid_option(self, locator, field_name, timeout=25):
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             try:
#                 element = self.scroll(locator)
#
#                 select = Select(element)
#
#                 valid_options = [
#                     option
#                     for option in select.options
#                     if option.text.strip()
#                     and option.text.strip().lower() not in [
#                         "select",
#                         "--select--",
#                         "-select-",
#                         "select course",
#                         "select semester",
#                         "select fees type"
#                     ]
#                 ]
#
#                 if len(valid_options) > 0:
#                     selected_text = valid_options[0].text.strip()
#
#                     select.select_by_visible_text(selected_text)
#
#                     time.sleep(1)
#
#                     return selected_text
#
#             except StaleElementReferenceException:
#                 pass
#
#             time.sleep(1)
#
#         raise AssertionError(
#             f"No valid {field_name} option found."
#         )
#
#     def select_course(self):
#         try:
#             self.select_by_visible_text(
#                 self.COURSE,
#                 "5-year B.A.LL.B"
#             )
#
#             return "5-year B.A.LL.B"
#
#         except Exception:
#             return self.select_first_valid_option(
#                 self.COURSE,
#                 "course"
#             )
#
#     def select_semester(self):
#         self.wait_for_dropdown_options(
#             self.SEMESTER,
#             "semester"
#         )
#
#         try:
#             self.select_by_visible_text(
#                 self.SEMESTER,
#                 "Sem 1"
#             )
#
#             return "Sem 1"
#
#         except Exception:
#             return self.select_first_valid_option(
#                 self.SEMESTER,
#                 "semester"
#             )
#
#     def select_show_course(self):
#         try:
#             self.select_by_visible_text(
#                 self.SHOW_COURSE,
#                 "5-year B.A.LL.B"
#             )
#
#             return "5-year B.A.LL.B"
#
#         except Exception:
#             return self.select_first_valid_option(
#                 self.SHOW_COURSE,
#                 "show course"
#             )
#
#     def select_fees_type(self, fees_type_name=None):
#         self.wait_for_dropdown_options(
#             self.FEES_TYPE,
#             "fees type"
#         )
#
#         if fees_type_name:
#             self.select_by_visible_text(
#                 self.FEES_TYPE,
#                 fees_type_name
#             )
#
#             return fees_type_name
#
#         return self.select_first_valid_option(
#             self.FEES_TYPE,
#             "fees type"
#         )
#
#     def enter_last_date(self, date_value):
#         self.enter_date(
#             self.LAST_DATE,
#             date_value
#         )
#
#     def enter_amount(self, amount):
#         self.enter_text(
#             self.AMOUNT,
#             amount
#         )
#
#     def click_add(self):
#         self.click(self.ADD_BUTTON)
#
#     def click_save(self):
#         self.click(self.SAVE_BUTTON)
#
#     def click_update(self):
#         self.click(self.UPDATE_BUTTON)
#
#     def click_cancel(self):
#         self.click(self.CANCEL_BUTTON)
#
#     def click_search(self):
#         self.click(self.SEARCH_BUTTON)
#
#     def add_fees_type_amount(self, fees_type_name, amount):
#         selected_fees_type = self.select_fees_type(
#             fees_type_name
#         )
#
#         self.enter_amount(amount)
#
#         self.click_add()
#
#         return selected_fees_type
#
#     def get_table_rows(self):
#         self.wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//table//tbody//tr")
#             )
#         )
#
#         return [
#             row for row in self.driver.find_elements(
#                 By.XPATH,
#                 "//table//tbody//tr"
#             )
#             if row.is_displayed() and row.text.strip()
#         ]
#
#     def wait_for_added_fee_type_row(self, expected_values, timeout=25):
#         expected_values = [
#             self.normalize_text(value)
#             for value in expected_values
#         ]
#
#         end_time = time.time() + timeout
#
#         while time.time() < end_time:
#             try:
#                 rows = self.get_table_rows()
#
#                 for row in rows:
#                     row_text = self.normalize_text(row.text)
#
#                     if all(
#                         value in row_text
#                         for value in expected_values
#                     ):
#                         return row
#
#             except StaleElementReferenceException:
#                 pass
#
#             time.sleep(1)
#
#         raise AssertionError(
#             f"Fees row not found for: {expected_values}"
#         )
#
#     def get_exact_show_row_by_values(
#             self,
#             expected_values,
#             timeout=25
#     ):
#         return self.wait_for_added_fee_type_row(
#             expected_values,
#             timeout
#         )
#
#     def click_edit_for_exact_show_row(self, expected_values):
#         self.scroll_table_to_right()
#
#         row = self.get_exact_show_row_by_values(
#             expected_values
#         )
#
#         edit_button = row.find_element(
#             By.XPATH,
#             "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[1]"
#         )
#
#         self.driver.execute_script(
#             "arguments[0].scrollIntoView({block:'center'});",
#             edit_button
#         )
#
#         try:
#             edit_button.click()
#
#         except Exception:
#             self.driver.execute_script(
#                 "arguments[0].click();",
#                 edit_button
#             )
#
#         time.sleep(2)
#
#     def get_page_text(self):
#         return " ".join(
#             self.driver.find_element(
#                 By.XPATH,
#                 "//body"
#             ).text.split()
#         )
#
#     def login(self, email, password):
#         self.enter_text(
#             self.EMAIL,
#             email
#         )
#
#         self.enter_text(
#             self.PASSWORD,
#             password
#         )
#
#         self.click(self.LOGIN_BUTTON)

# pages/fees_structure_page.py

# pages/fees_structure_page.py

import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class FeesStructurePage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    COURSE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
    )

    SEMESTER = (
        By.XPATH,
        "//label[contains(normalize-space(),'Semester')]/following::select[1]"
    )

    LAST_DATE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Last Date')]/following::input[1]"
    )

    FEES_TYPE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Fees Type')]/following::select[1]"
    )

    AMOUNT = (
        By.XPATH,
        "//label[contains(normalize-space(),'Amount')]/following::input[1]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add']"
    )

    SAVE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Save']"
    )

    UPDATE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Update']"
    )

    CANCEL_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Cancel']"
    )

    SHOW_COURSE = (
        By.XPATH,
        "(//select[@formcontrolname='course_id'])[2]"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def normalize_text(self, text):
        return " ".join(str(text).lower().split()).strip()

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

        time.sleep(1)

    def enter_text(self, locator, text):
        element = self.scroll(locator)

        element.clear()

        element.send_keys(str(text))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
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

        time.sleep(1)

    def scroll_page_top(self):
        self.driver.execute_script(
            "window.scrollTo(0, 0);"
        )

        time.sleep(1)

    def scroll_page_bottom(self):
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(1)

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

    def select_by_visible_text(self, locator, visible_text):
        element = self.scroll(locator)

        Select(element).select_by_visible_text(visible_text)

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            """,
            element
        )

        time.sleep(1)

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
                        "select semester",
                        "select fees type"
                    ]
                ]

                if len(valid_options) > 0:
                    selected_text = valid_options[0].text.strip()

                    select.select_by_visible_text(selected_text)

                    time.sleep(1)

                    return selected_text

            except StaleElementReferenceException:
                pass

            time.sleep(1)

        raise AssertionError(
            f"No valid {field_name} option found."
        )

    def select_course(self):
        try:
            self.select_by_visible_text(
                self.COURSE,
                "5-year B.A.LL.B"
            )

            return "5-year B.A.LL.B"

        except Exception:
            return self.select_first_valid_option(
                self.COURSE,
                "course"
            )

    def select_semester(self):
        self.wait_for_dropdown_options(
            self.SEMESTER,
            "semester"
        )

        try:
            self.select_by_visible_text(
                self.SEMESTER,
                "Sem 1"
            )

            return "Sem 1"

        except Exception:
            return self.select_first_valid_option(
                self.SEMESTER,
                "semester"
            )

    def select_show_course(self):
        try:
            self.select_by_visible_text(
                self.SHOW_COURSE,
                "5-year B.A.LL.B"
            )

            return "5-year B.A.LL.B"

        except Exception:
            return self.select_first_valid_option(
                self.SHOW_COURSE,
                "show course"
            )

    def select_fees_type(self, fees_type_name=None):
        self.wait_for_dropdown_options(
            self.FEES_TYPE,
            "fees type"
        )

        if fees_type_name:
            self.select_by_visible_text(
                self.FEES_TYPE,
                fees_type_name
            )

            return fees_type_name

        return self.select_first_valid_option(
            self.FEES_TYPE,
            "fees type"
        )

    def enter_last_date(self, date_value):
        self.enter_date(
            self.LAST_DATE,
            date_value
        )

    def enter_amount(self, amount):
        self.enter_text(
            self.AMOUNT,
            amount
        )

    def click_add(self):
        self.click(self.ADD_BUTTON)

    def click_save(self):
        self.click(self.SAVE_BUTTON)

    def click_update(self):
        self.click(self.UPDATE_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def click_search(self):
        self.click(self.SEARCH_BUTTON)

    def add_fees_type_amount(self, fees_type_name, amount):
        selected_fees_type = self.select_fees_type(
            fees_type_name
        )

        self.enter_amount(amount)

        self.click_add()

        return selected_fees_type

    def get_table_rows(self):
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//table//tbody//tr")
            )
        )

        return [
            row for row in self.driver.find_elements(
                By.XPATH,
                "//table//tbody//tr"
            )
            if row.is_displayed() and row.text.strip()
        ]

    def wait_for_added_fee_type_row(self, expected_values, timeout=25):
        expected_values = [
            self.normalize_text(value)
            for value in expected_values
        ]

        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                rows = self.get_table_rows()

                for row in rows:
                    row_text = self.normalize_text(row.text)

                    if all(
                        value in row_text
                        for value in expected_values
                    ):
                        return row

            except StaleElementReferenceException:
                pass

            time.sleep(1)

        raise AssertionError(
            f"Fees row not found for: {expected_values}"
        )

    def get_exact_show_row_by_values(
            self,
            expected_values,
            timeout=25
    ):
        return self.wait_for_added_fee_type_row(
            expected_values,
            timeout
        )

    def click_edit_for_exact_show_row(self, expected_values):
        self.scroll_table_to_right()

        row = self.get_exact_show_row_by_values(
            expected_values
        )

        edit_button = row.find_element(
            By.XPATH,
            "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[1]"
        )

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

        time.sleep(2)

    def clear_amount(self):
        self.enter_text(
            self.AMOUNT,
            ""
        )

    def delete_current_fee_row(self):
        rows = self.get_table_rows()

        for row in rows:
            row_text = self.normalize_text(row.text)

            if row_text:
                delete_button = row.find_element(
                    By.XPATH,
                    "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[last()]"
                )

                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});",
                    delete_button
                )

                try:
                    delete_button.click()

                except Exception:
                    self.driver.execute_script(
                        "arguments[0].click();",
                        delete_button
                    )

                time.sleep(2)

                return True

        raise AssertionError(
            "Delete button not found."
        )

    # def wait_for_fee_row_removed(self, fee_type_name, timeout=20):
    #     fee_type_name = self.normalize_text(
    #         fee_type_name
    #     )
    #
    #     end_time = time.time() + timeout
    #
    #     while time.time() < end_time:
    #         try:
    #             page_text = self.normalize_text(
    #                 self.driver.find_element(
    #                     By.XPATH,
    #                     "//body"
    #                 ).text
    #             )
    #
    #             if fee_type_name not in page_text:
    #                 return True
    #
    #         except StaleElementReferenceException:
    #             pass
    #
    #         time.sleep(1)
    #
    #     raise AssertionError(
    #         f"{fee_type_name} still visible after delete."
    #     )

    def wait_for_fee_row_removed(self, fee_type_name, timeout=30):
        fee_type_name = self.normalize_text(fee_type_name)

        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                rows = self.driver.find_elements(
                    By.XPATH,
                    "//table//tbody//tr"
                )

                still_present = False

                for row in rows:
                    try:
                        if not row.is_displayed():
                            continue

                        row_text = self.normalize_text(row.text)

                        if fee_type_name in row_text:
                            still_present = True
                            break

                    except StaleElementReferenceException:
                        continue

                if not still_present:
                    return True

            except StaleElementReferenceException:
                return True

            time.sleep(1)

        raise AssertionError(
            f"{fee_type_name} still visible after delete (table not updated in UI)."
        )

    def delete_saved_fees_structure(self, expected_values):
        self.scroll_table_to_right()

        row = self.get_exact_show_row_by_values(
            expected_values
        )

        delete_button = row.find_element(
            By.XPATH,
            "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[last()]"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            delete_button
        )

        try:
            delete_button.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                delete_button
            )

        time.sleep(2)

        # Confirmation popup
        confirm_delete_button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[normalize-space()='Yes, delete It!']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            confirm_delete_button
        )

        try:
            confirm_delete_button.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                confirm_delete_button
            )

        time.sleep(3)

    def get_page_text(self):
        return " ".join(
            self.driver.find_element(
                By.XPATH,
                "//body"
            ).text.split()
        )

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
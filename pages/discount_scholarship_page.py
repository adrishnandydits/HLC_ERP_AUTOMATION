# pages/discount_scholarship_page.py

import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class DiscountScholarshipPage:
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

    COURSE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
    )

    TYPE = (
        By.XPATH,
        "//label[normalize-space()='Type']/following::select[1]"
    )

    SCHOLARSHIP_CODE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Scholarship Code')]/following::input[1]"
    )

    SCHOLARSHIP_GROUP = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Scholarship group')]/following::select[1]"
    )

    AMOUNT = (
        By.XPATH,
        "//label[contains(normalize-space(),'Amount')]/following::input[1]"
    )

    DESCRIPTION = (
        By.XPATH,
        "//label[contains(normalize-space(),'Description')]/following::input[1]"
    )

    GRANT_SEMESTER = (
        By.XPATH,
        "//label[contains(normalize-space(),'Choose Semester to Grant Scholarship')]/following::select[1]"
    )

    STUDENT_SEARCH = (
        By.XPATH,
        "//label[normalize-space()='Search']/following::input[1]"
    )

    SEARCH_OR_FILTER = (
        By.XPATH,
        "//input[@placeholder='Search Or Filter']"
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

    YES_SAVE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Yes, save it!']"
    )

    YES_UPDATE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Yes, update it!']"
    )

    YES_DELETE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Yes, delete It!']"
    )

    NEXT_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Next') and not(@disabled)]"
    )

    RESULT_TABLE = (
        By.XPATH,
        "//table"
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
            self.wait.until(
                lambda d: element.is_displayed()
                and element.is_enabled()
            )

            element.click()

        except Exception:
            self.driver.execute_script(
                "arguments[0].click();",
                element
            )

        time.sleep(1.5)

    def enter_text(self, locator, text):
        element = self.scroll(locator)

        input_type = element.get_attribute("type")

        assert input_type != "file", (
            f"Wrong locator used. "
            f"Tried to enter text into file input. "
            f"Value: {text}"
        )

        element.clear()

        time.sleep(0.5)

        element.send_keys(str(text))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(
                new Event('input', { bubbles: true })
            );

            arguments[0].dispatchEvent(
                new Event('change', { bubbles: true })
            );

            arguments[0].dispatchEvent(
                new Event('blur', { bubbles: true })
            );
            """,
            element
        )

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
            const tableContainers =
                document.querySelectorAll('div, table');

            for (const el of tableContainers) {
                if (el.scrollWidth > el.clientWidth) {
                    el.scrollLeft = el.scrollWidth;
                }
            }
            """
        )

        time.sleep(1)

    def select_by_visible_text(
            self,
            locator,
            visible_text
    ):
        element = self.scroll(locator)

        try:
            Select(element).select_by_visible_text(
                visible_text
            )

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
            arguments[0].dispatchEvent(
                new Event('input', { bubbles: true })
            );

            arguments[0].dispatchEvent(
                new Event('change', { bubbles: true })
            );

            arguments[0].dispatchEvent(
                new Event('blur', { bubbles: true })
            );
            """,
            element
        )

        time.sleep(1.5)

    def select_first_valid_option(
            self,
            locator,
            field_name,
            timeout=25
    ):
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
                        "select type",
                        "select scholarship group",
                        "select semester"
                    ]
                ]

                if len(valid_options) > 0:
                    selected_text = (
                        valid_options[0].text.strip()
                    )

                    select.select_by_visible_text(
                        selected_text
                    )

                    self.driver.execute_script(
                        """
                        arguments[0].dispatchEvent(
                            new Event('input', { bubbles: true })
                        );

                        arguments[0].dispatchEvent(
                            new Event('change', { bubbles: true })
                        );

                        arguments[0].dispatchEvent(
                            new Event('blur', { bubbles: true })
                        );
                        """,
                        element
                    )

                    time.sleep(1.5)

                    return selected_text

            except StaleElementReferenceException:
                pass

            time.sleep(1)

        raise AssertionError(
            f"No valid {field_name} option found."
        )

    def wait_for_dropdown_options(
            self,
            locator,
            field_name,
            timeout=25
    ):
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
            f"{field_name} dropdown options "
            f"did not load."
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

    def select_type(self):
        self.wait_for_dropdown_options(
            self.TYPE,
            "type"
        )

        try:
            self.select_by_visible_text(
                self.TYPE,
                "Scholarship"
            )

            return "Scholarship"

        except Exception:
            return self.select_first_valid_option(
                self.TYPE,
                "type"
            )

    def select_scholarship_group(self):
        try:
            return self.select_first_valid_option(
                self.SCHOLARSHIP_GROUP,
                "scholarship group",
                timeout=10
            )

        except Exception:
            return ""

    def select_grant_semester(self):
        self.wait_for_dropdown_options(
            self.GRANT_SEMESTER,
            "semester"
        )

        try:
            self.select_by_visible_text(
                self.GRANT_SEMESTER,
                "Sem 1"
            )

            return "Sem 1"

        except Exception:
            return self.select_first_valid_option(
                self.GRANT_SEMESTER,
                "semester"
            )

    def enter_scholarship_code(self, value):
        self.enter_text(
            self.SCHOLARSHIP_CODE,
            value
        )

    def enter_amount(self, value):
        self.enter_text(
            self.AMOUNT,
            value
        )

    def enter_description(self, value):
        self.enter_text(
            self.DESCRIPTION,
            value
        )

    def enter_student_search(self, value):
        self.enter_text(
            self.STUDENT_SEARCH,
            value
        )

    def enter_search_or_filter(self, value):
        element = self.scroll(
            self.SEARCH_OR_FILTER
        )

        element.clear()

        time.sleep(0.5)

        element.send_keys(str(value))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(
                new Event('input', { bubbles: true })
            );

            arguments[0].dispatchEvent(
                new Event('change', { bubbles: true })
            );
            """,
            element
        )

        time.sleep(2)

    def get_visible_student_checkboxes(
            self,
            timeout=25
    ):
        end_time = time.time() + timeout

        while time.time() < end_time:
            checkboxes = self.driver.find_elements(
                By.XPATH,
                "//input[@type='checkbox']"
            )

            visible_checkboxes = []

            for checkbox in checkboxes:
                try:
                    if checkbox.is_displayed():
                        visible_checkboxes.append(
                            checkbox
                        )

                except StaleElementReferenceException:
                    continue

            if len(visible_checkboxes) > 0:
                return visible_checkboxes

            time.sleep(1)

        raise AssertionError(
            "No visible student checkbox found."
        )

    def get_checkbox_label_text(self, checkbox):
        label_text = self.driver.execute_script(
            """
            const checkbox = arguments[0];

            if (checkbox.id) {
                const label = document.querySelector(
                    `label[for="${checkbox.id}"]`
                );

                if (
                    label &&
                    label.innerText.trim()
                ) {
                    return label.innerText.trim();
                }
            }

            let node = checkbox.nextSibling;

            while (node) {
                if (
                    node.textContent &&
                    node.textContent.trim()
                ) {
                    return node.textContent.trim();
                }

                node = node.nextSibling;
            }

            let parent = checkbox.parentElement;

            for (
                let i = 0;
                i < 5 && parent;
                i++
            ) {
                if (
                    parent.innerText &&
                    parent.innerText.trim()
                ) {
                    return parent.innerText.trim();
                }

                parent = parent.parentElement;
            }

            return "";
            """,
            checkbox
        )

        return " ".join(label_text.split())

    def select_first_student_checkbox(self):
        checkboxes = (
            self.get_visible_student_checkboxes()
        )

        for checkbox in checkboxes:
            try:
                if (
                        checkbox.is_displayed()
                        and checkbox.is_enabled()
                        and not checkbox.is_selected()
                ):
                    self.driver.execute_script(
                        """
                        arguments[0].scrollIntoView(
                            {block:'center'}
                        );
                        """,
                        checkbox
                    )

                    student_name = (
                        self.get_checkbox_label_text(
                            checkbox
                        )
                    )

                    try:
                        checkbox.click()

                    except Exception:
                        self.driver.execute_script(
                            "arguments[0].click();",
                            checkbox
                        )

                    time.sleep(1)

                    return student_name

            except StaleElementReferenceException:
                continue

        raise AssertionError(
            "No selectable student checkbox found."
        )

    def click_submit(self):
        self.click(
            self.SUBMIT_BUTTON
        )

    def confirm_save(self):
        self.click(
            self.YES_SAVE_BUTTON
        )

    def click_update(self):
        self.click(
            self.UPDATE_BUTTON
        )

    def confirm_update(self):
        self.click(
            self.YES_UPDATE_BUTTON
        )

    def click_cancel(self):
        self.click(
            self.CANCEL_BUTTON
        )

    def go_to_last_page(self):
        while True:
            try:
                next_button = (
                    self.driver.find_element(
                        *self.NEXT_BUTTON
                    )
                )

                if not next_button.is_enabled():
                    break

                self.driver.execute_script(
                    """
                    arguments[0].scrollIntoView(
                        {block:'center'}
                    );
                    """,
                    next_button
                )

                next_button.click()

                time.sleep(2)

            except Exception:
                break

    def get_table_rows(self):
        return self.driver.find_elements(
            By.XPATH,
            "//table//tbody//tr"
        )

    def get_exact_row_by_values(
            self,
            expected_values,
            timeout=30
    ):
        expected_values = [
            str(value).lower().strip()
            for value in expected_values
        ]

        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                self.wait.until(
                    EC.presence_of_element_located(
                        (
                            By.XPATH,
                            "//table//tbody//tr"
                        )
                    )
                )

                rows = self.get_table_rows()

                for row in rows:
                    try:
                        row_text = " ".join(
                            row.text.lower().split()
                        )

                        if all(
                                value in row_text
                                for value
                                in expected_values
                        ):
                            return row

                    except StaleElementReferenceException:
                        continue

            except Exception:
                pass

            time.sleep(1)

        raise AssertionError(
            f"Row not found for values: "
            f"{expected_values}"
        )

    def click_edit_for_exact_row(
            self,
            expected_values
    ):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(
            expected_values
        )

        edit_button = row.find_element(
            By.XPATH,
            "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[1]"
        )

        self.driver.execute_script(
            """
            arguments[0].scrollIntoView(
                {block:'center'}
            );
            """,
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

    def click_delete_for_exact_row(
            self,
            expected_values
    ):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(
            expected_values
        )

        delete_button = row.find_element(
            By.XPATH,
            "(.//*[local-name()='svg' or self::i or self::button or self::mat-icon])[last()]"
        )

        self.driver.execute_script(
            """
            arguments[0].scrollIntoView(
                {block:'center'}
            );
            """,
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

    def confirm_delete(self):
        self.click(
            self.YES_DELETE_BUTTON
        )

    def login(
            self,
            email,
            password
    ):
        self.enter_text(
            self.EMAIL,
            email
        )

        self.enter_text(
            self.PASSWORD,
            password
        )

        self.click(
            self.LOGIN_BUTTON
        )
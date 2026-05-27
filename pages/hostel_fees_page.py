import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class HostelFeesPage:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD = (By.XPATH, "//input[@type='password' or @name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")

    COURSE = (
        By.XPATH,
        "//label[contains(normalize-space(),'Select Course')]/following::select[1]"
    )

    TYPE = (
        By.XPATH,
        "//label[normalize-space()='Type']/following::select[1]"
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
        "//label[contains(normalize-space(),'Choose Semester to Grant Hostel')]/following::select[1]"
    )

    STUDENT_SEARCH = (
        By.XPATH,
        "//label[normalize-space()='Search']/following::input[1]"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )

    SEARCH_OR_FILTER = (
        By.XPATH,
        "(//table/preceding::input[contains(@placeholder,'Search') or contains(@placeholder,'Filter')])[last()]"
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

    def scroll_page_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.8)

    def scroll_page_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(0.8)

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
                        "select type",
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

    def select_type(self):
        self.wait_for_dropdown_options(self.TYPE, "type", timeout=25)

        try:
            self.select_by_visible_text(self.TYPE, "Hostel Fees")
            return "Hostel Fees"
        except Exception:
            return self.select_first_valid_option(
                self.TYPE,
                "type",
                timeout=25
            )

    def select_grant_semester(self):
        self.wait_for_dropdown_options(self.GRANT_SEMESTER, "semester", timeout=25)

        try:
            self.select_by_visible_text(self.GRANT_SEMESTER, "Sem 1")
            return "Sem 1"
        except Exception:
            return self.select_first_valid_option(
                self.GRANT_SEMESTER,
                "grant semester",
                timeout=25
            )

    def enter_amount(self, value):
        self.enter_text(self.AMOUNT, value)

    def enter_description(self, value):
        self.enter_text(self.DESCRIPTION, value)

    def enter_student_search(self, value):
        self.enter_text(self.STUDENT_SEARCH, value)

    def clear_and_enter_table_search(self, value):
        search_input = self.wait.until(
            EC.presence_of_element_located(self.SEARCH_OR_FILTER)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            search_input
        )

        time.sleep(0.5)

        search_input.clear()
        search_input.send_keys(str(value))

        self.driver.execute_script(
            """
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('keyup', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
            """,
            search_input
        )

        time.sleep(2)

    def enter_search_or_filter(self, value):
        self.clear_and_enter_table_search(value)

    def get_visible_student_checkboxes(self, timeout=25):
        end_time = time.time() + timeout

        while time.time() < end_time:
            checkboxes = self.driver.find_elements(By.XPATH, "//input[@type='checkbox']")

            visible_checkboxes = []

            for checkbox in checkboxes:
                try:
                    if checkbox.is_displayed():
                        visible_checkboxes.append(checkbox)
                except StaleElementReferenceException:
                    continue

            if len(visible_checkboxes) > 0:
                return visible_checkboxes

            time.sleep(1)

        raise AssertionError("No visible student checkbox found.")

    def get_checkbox_label_text(self, checkbox):
        label_text = self.driver.execute_script(
            """
            const checkbox = arguments[0];

            if (checkbox.id) {
                const label = document.querySelector(`label[for="${checkbox.id}"]`);
                if (label && label.innerText.trim()) {
                    return label.innerText.trim();
                }
            }

            let node = checkbox.nextSibling;

            while (node) {
                if (node.textContent && node.textContent.trim()) {
                    return node.textContent.trim();
                }
                node = node.nextSibling;
            }

            let parent = checkbox.parentElement;

            for (let i = 0; i < 5 && parent; i++) {
                if (parent.innerText && parent.innerText.trim()) {
                    return parent.innerText.trim();
                }

                parent = parent.parentElement;
            }

            return "";
            """,
            checkbox
        )

        label_text = " ".join(label_text.split())

        if label_text:
            label_text = label_text.replace("✓", "").strip()

        return label_text

    def select_first_student_checkbox(self):
        checkboxes = self.get_visible_student_checkboxes(timeout=25)

        checkbox = checkboxes[3]

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            checkbox
        )

        time.sleep(0.5)

        student_name = self.get_checkbox_label_text(checkbox)

        if not checkbox.is_selected():
            try:
                checkbox.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", checkbox)

        time.sleep(1)

        return student_name

    def select_first_two_student_checkboxes(self):
        checkboxes = self.get_visible_student_checkboxes(timeout=25)

        selected_students = []

        for checkbox in checkboxes[:2]:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                checkbox
            )

            time.sleep(0.4)

            student_name = self.get_checkbox_label_text(checkbox)

            if not checkbox.is_selected():
                try:
                    checkbox.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", checkbox)

            if student_name:
                selected_students.append(student_name)

            time.sleep(0.5)

        assert len(selected_students) > 0, "No student checkbox was selected."

        return selected_students

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def click_update(self):
        self.click(self.UPDATE_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def get_table_rows(self):
        return self.driver.find_elements(By.XPATH, "//table//tbody//tr")

    def get_exact_row_by_values(self, expected_values, timeout=25):
        expected_values = [
            str(value).lower().strip()
            for value in expected_values
            if str(value).strip()
        ]

        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                rows = self.get_table_rows()

                for row in rows:
                    row_text = " ".join(row.text.lower().split())

                    if all(value in row_text for value in expected_values):
                        return row

            except StaleElementReferenceException:
                time.sleep(1)

            time.sleep(1)

        table_text = ""

        try:
            table_text = self.driver.find_element(By.XPATH, "//table//tbody").text
        except Exception:
            table_text = ""

        raise AssertionError(
            f"Exact hostel fees row not found. "
            f"Expected values: {expected_values}. "
            f"Actual table text: {table_text}"
        )

    def click_edit_for_exact_row(self, expected_values):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(expected_values)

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
            self.driver.execute_script("arguments[0].click();", edit_button)

        time.sleep(1.5)

    def click_delete_for_exact_row(self, expected_values):
        self.scroll_table_to_right()

        row = self.get_exact_row_by_values(expected_values)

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
            self.driver.execute_script("arguments[0].click();", delete_button)

        time.sleep(1.5)

    def confirm_delete(self):
        self.click(self.YES_DELETE_BUTTON)

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
from pages.manual_fees_page import ManualFeesPage

import pytest
import random
import time

from selenium import webdriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
MANUAL_FEES_URL = "https://devanttest.in/hlc_test/#/fees-collection/manual-fees"

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

RANDOM_NUMBER = random.randint(1000, 9999)

PAYMENT_DATE = "13-05-2026"
FROM_DATE = "13-01-2026"
TO_DATE = "13-05-2026"

AMOUNT = str(5000 + RANDOM_NUMBER)


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def add_step(steps, driver, name, status="PASS", reason=""):
    image_path = ""

    try:
        image_path = take_screenshot(
            driver,
            name.lower().replace(" ", "_")
        )
    except Exception:
        image_path = ""

    steps.append({
        "name": name,
        "status": status,
        "reason": reason,
        "image": image_path
    })


def verify_no_validation_error(driver):
    errors = driver.find_elements(
        By.XPATH,
        "//*[contains(text(),'required') or contains(text(),'Required') or contains(text(),'invalid') or contains(text(),'Invalid')]"
    )

    visible_errors = []

    for error in errors:
        try:
            if error.is_displayed() and error.text.strip():
                visible_errors.append(error.text.strip())
        except StaleElementReferenceException:
            continue

    assert len(visible_errors) == 0, f"Validation error found: {visible_errors}"


def wait_for_table_or_validation(driver, timeout=25):
    end_time = time.time() + timeout

    while time.time() < end_time:
        try:
            errors = driver.find_elements(
                By.XPATH,
                "//*[contains(text(),'required') or contains(text(),'Required') or contains(text(),'invalid') or contains(text(),'Invalid')]"
            )

            visible_errors = []

            for error in errors:
                try:
                    if error.is_displayed() and error.text.strip():
                        visible_errors.append(error.text.strip())
                except StaleElementReferenceException:
                    continue

            if visible_errors:
                raise AssertionError(
                    f"Validation error found after submit/search: {visible_errors}"
                )

            no_data_elements = driver.find_elements(
                By.XPATH,
                "//*[contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no data') "
                "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no record') "
                "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no records')]"
            )

            visible_no_data = []

            for element in no_data_elements:
                try:
                    if element.is_displayed() and element.text.strip():
                        visible_no_data.append(element.text.strip())
                except StaleElementReferenceException:
                    continue

            if visible_no_data:
                raise AssertionError(
                    f"No manual fees data found. Message shown: {visible_no_data}"
                )

            rows = driver.find_elements(By.XPATH, "//table//tbody//tr")

            for row in rows:
                try:
                    if row.is_displayed() and row.text.strip():
                        return True
                except StaleElementReferenceException:
                    continue

        except StaleElementReferenceException:
            pass

        time.sleep(1)

    raise AssertionError(
        "Manual Fees table/result was not loaded. "
        "No stable row appeared."
    )


def verify_exact_table_row_added(driver, expected_values, timeout=35):
    expected_values = [
        str(value).lower().strip()
        for value in expected_values
        if str(value).strip()
    ]

    end_time = time.time() + timeout

    while time.time() < end_time:
        try:
            rows = driver.find_elements(By.XPATH, "//table//tbody//tr")

            for row in rows:
                row_text = " ".join(row.text.lower().split())

                if all(value in row_text for value in expected_values):
                    return True

            body_text = " ".join(
                driver.find_element(By.XPATH, "//body").text.lower().split()
            )

            if all(value in body_text for value in expected_values):
                return True

        except StaleElementReferenceException:
            time.sleep(1)

        time.sleep(1)

    table_text = ""

    try:
        table_text = driver.find_element(By.XPATH, "//table//tbody").text
    except Exception:
        table_text = driver.find_element(By.XPATH, "//body").text

    raise AssertionError(
        f"Exact manual fees row not found. "
        f"Expected values: {expected_values}. "
        f"Actual table/body text: {table_text}"
    )


def verify_manual_fees_add_page(driver):
    wait = WebDriverWait(driver, 30)

    wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//label[contains(normalize-space(),'Select Course')]"
            )
        )
    )

    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "manual fees" in page_text, (
        "Manual Fees page heading was not found."
    )

    assert "add manual fees" in page_text, (
        "Add Manual Fees section/tab was not found."
    )

    assert "select course" in page_text, (
        "Select Course dropdown was not found."
    )

    assert "select semester" in page_text, (
        "Select Semester dropdown was not found."
    )

    assert "select student" in page_text, (
        "Select Student dropdown was not found."
    )

    assert "date of payment" in page_text, (
        "Date of Payment field was not found."
    )

    assert "amount" in page_text, (
        "Amount field was not found."
    )

    assert "submit" in page_text, (
        "Submit button was not found."
    )

    return True


def verify_manual_fees_show_page(driver):
    wait = WebDriverWait(driver, 30)

    wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//label[contains(normalize-space(),'From Date')]"
            )
        )
    )

    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "manual fees" in page_text, (
        "Manual Fees page heading was not found."
    )

    assert "show manual fees" in page_text, (
        "Show Manual Fees section/tab was not found."
    )

    assert "from date" in page_text, (
        "From Date field was not found."
    )

    assert "to date" in page_text, (
        "To Date field was not found."
    )

    assert "course name" in page_text, (
        "Course Name table header was not found."
    )

    assert "semester name" in page_text, (
        "Semester Name table header was not found."
    )

    assert "student name" in page_text, (
        "Student Name table header was not found."
    )

    assert "date of payment" in page_text, (
        "Date Of Payment table header was not found."
    )

    assert "amount" in page_text, (
        "Amount table header was not found."
    )

    return True


def verify_table_headers(driver):
    header_text = " ".join(
        driver.find_element(By.XPATH, "//table//thead").text.lower().split()
    )

    expected_headers = [
        "course name",
        "semester name",
        "student name",
        "date of payment",
        "amount",
        "download",
        "action"
    ]

    for header in expected_headers:
        assert header in header_text, (
            f"Expected Manual Fees table header not found: {header}. "
            f"Actual header text: {header_text}"
        )

    return True


def fill_manual_fees_form(page):
    page.scroll_page_top()

    selected_course = page.select_course()
    selected_semester = page.select_semester()
    selected_student = page.select_student()

    page.enter_date_of_payment(PAYMENT_DATE)
    page.enter_amount(AMOUNT)

    return selected_course, selected_semester, selected_student


def test_manual_fees_add_show_flow(driver):
    steps = []
    wait = WebDriverWait(driver, 20)

    try:
        page = ManualFeesPage(driver)

        driver.get(LOGIN_URL)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Open Login Page")

        page.enter_text(page.EMAIL, EMAIL)
        add_step(steps, driver, "Enter Email")

        page.enter_text(page.PASSWORD, PASSWORD)
        add_step(steps, driver, "Enter Password")

        page.click(page.LOGIN_BUTTON)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Login Button")

        driver.get(MANUAL_FEES_URL)

        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//label[contains(normalize-space(),'Select Course')]"
                )
            )
        )

        assert "manual-fees" in driver.current_url.lower()

        add_step(steps, driver, "Open Manual Fees Page")

        verify_manual_fees_add_page(driver)
        add_step(steps, driver, "Verify Add Manual Fees Page")

        (
            SELECTED_COURSE,
            SELECTED_SEMESTER,
            SELECTED_STUDENT
        ) = fill_manual_fees_form(page)

        add_step(
            steps,
            driver,
            "Fill Manual Fees Form",
            "PASS",
            reason=(
                f"Course: {SELECTED_COURSE}, "
                f"Semester: {SELECTED_SEMESTER}, "
                f"Student: {SELECTED_STUDENT}, "
                f"Amount: {AMOUNT}"
            )
        )

        page.click_submit()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Submit Button")

        verify_no_validation_error(driver)

        page.click_show_manual_fees_tab()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Open Show Manual Fees Tab")

        verify_manual_fees_show_page(driver)
        add_step(steps, driver, "Verify Show Manual Fees Page")

        page.enter_from_date(FROM_DATE)
        add_step(steps, driver, "Enter From Date")

        page.enter_to_date(TO_DATE)
        add_step(steps, driver, "Enter To Date")

        page.click_show_submit()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Show Manual Fees Submit Button")

        verify_no_validation_error(driver)

        wait_for_table_or_validation(driver, timeout=25)
        add_step(steps, driver, "Load Manual Fees List")

        EXPECTED_ROW_VALUES = [
            SELECTED_COURSE,
            SELECTED_SEMESTER,
            SELECTED_STUDENT,
            AMOUNT
        ]

        verify_exact_table_row_added(
            driver,
            EXPECTED_ROW_VALUES,
            timeout=35
        )
        add_step(steps, driver, "Verify Manual Fees Added In Show List")

    except Exception as e:
        error_reason = str(e).strip()

        if not error_reason:
            error_reason = "No detailed error message returned by Selenium."

        error_reason = f"{type(e).__name__}: {error_reason}"

        try:
            add_step(
                steps,
                driver,
                "Test Failed",
                "FAIL",
                reason=error_reason
            )
        except Exception:
            steps.append({
                "name": "Test Failed",
                "status": "FAIL",
                "reason": error_reason,
                "image": ""
            })

        raise e

    finally:
        create_pdf_report("Manual_Fees_Test_Report", steps)
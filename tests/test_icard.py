from pages.icard_page import IcardPage

import pytest
import time

from selenium import webdriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
ICARD_URL = "https://devanttest.in/hlc_test/#/others/icard"

EMAIL = "admin@admin.com"
PASSWORD = "12345678"


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def add_step(steps, driver, name, status="PASS", reason=""):
    screenshot_path = ""

    try:
        screenshot_path = take_screenshot(
            driver,
            name.lower().replace(" ", "_")
        )
    except Exception as screenshot_error:
        screenshot_path = ""

        screenshot_reason = (
            f"Screenshot failed: {type(screenshot_error).__name__}: {str(screenshot_error)}"
        )

        if reason:
            reason = f"{reason}\n{screenshot_reason}"
        else:
            reason = screenshot_reason

    steps.append({
        "name": name,
        "status": status,
        "reason": reason,
        "image": screenshot_path
    })


def verify_icard_page(driver):
    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "icard" in page_text, (
        "Icard page heading was not found."
    )

    assert "student" in page_text, (
        "Student tab was not found on Icard page."
    )

    assert "staff" in page_text, (
        "Staff tab was not found on Icard page."
    )

    return True


def verify_student_table(driver):
    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "name" in page_text, (
        "Name column was not found in Icard student table."
    )

    assert "date of birth" in page_text, (
        "Date Of Birth column was not found in Icard student table."
    )

    assert "email" in page_text, (
        "Email column was not found in Icard student table."
    )

    assert "generate" in page_text, (
        "Generate button was not found in Icard student table."
    )

    return True


def verify_icard_modal_details(driver):
    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.split()
    )

    assert "Icard" in page_text, (
        "Icard modal title was not found."
    )

    assert (
        "Student Name" in page_text
        or "Staff Name" in page_text
    ), (
        "Student/Staff name was not found inside Icard modal."
    )

    assert "Identity No." in page_text, (
        "Identity No. was not found inside Icard modal."
    )

    return True


def test_icard_student_generate_flow(driver):
    steps = []
    wait = WebDriverWait(driver, 20)

    try:
        page = IcardPage(driver)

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

        driver.get(ICARD_URL)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))

        assert "icard" in driver.current_url.lower(), (
            f"Icard page did not open. Current URL: {driver.current_url}"
        )

        add_step(steps, driver, "Open Icard Page")

        verify_icard_page(driver)
        add_step(steps, driver, "Verify Icard Page")

        page.click_student_tab()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Student Tab")

        page.wait_for_table_rows(timeout=35)
        verify_student_table(driver)
        add_step(steps, driver, "Verify Student Icard Table")

        page.click_first_generate_button()
        add_step(steps, driver, "Click Generate Button")

        page.wait_for_icard_modal(timeout=35)
        verify_icard_modal_details(driver)
        add_step(steps, driver, "Verify Icard Modal Opened")

        page.close_icard_modal()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Close Icard Modal")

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
        create_pdf_report("Icard_Test_Report", steps)

from pages.promote_students_page import PromoteStudentsPage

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

PROMOTE_STUDENTS_URL = (
    "https://devanttest.in/hlc_test/#/academics/promote-students"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()

    driver.maximize_window()

    yield driver

    try:
        driver.quit()
    except Exception:
        pass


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


def verify_promote_students_page(driver):
    page_text = " ".join(
        driver.find_element(By.TAG_NAME, "body").text.lower().split()
    )

    assert "promote students" in page_text
    assert "promote from" in page_text
    assert "promote to" in page_text

    return True


def verify_first_student_selected(driver):
    checkboxes = driver.find_elements(
        By.XPATH,
        "//table//tbody//input[@type='checkbox']"
    )

    for checkbox in checkboxes:
        try:
            if checkbox.is_selected():
                return True

        except StaleElementReferenceException:
            continue

    raise AssertionError(
        "Student checkbox was not selected."
    )


def wait_for_student_list(driver, timeout=25):
    end_time = time.time() + timeout

    while time.time() < end_time:
        rows = driver.find_elements(
            By.XPATH,
            "//table//tbody//tr"
        )

        for row in rows:
            try:
                if row.is_displayed() and row.text.strip():
                    return True

            except StaleElementReferenceException:
                continue

        time.sleep(1)

    raise AssertionError(
        "Student table data not loaded."
    )


def test_promote_students_flow(driver):
    steps = []

    wait = WebDriverWait(driver, 20)

    try:
        page = PromoteStudentsPage(driver)

        driver.get(LOGIN_URL)

        page.wait_page_ready()

        add_step(
            steps,
            driver,
            "Open Login Page"
        )

        page.enter_text(
            page.EMAIL,
            EMAIL
        )

        add_step(
            steps,
            driver,
            "Enter Email"
        )

        page.enter_text(
            page.PASSWORD,
            PASSWORD
        )

        add_step(
            steps,
            driver,
            "Enter Password"
        )

        page.click(page.LOGIN_BUTTON)

        page.wait_page_ready()

        add_step(
            steps,
            driver,
            "Click Login Button"
        )

        driver.get(PROMOTE_STUDENTS_URL)

        page.wait_page_ready()

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        assert "promote-students" in driver.current_url.lower()

        add_step(
            steps,
            driver,
            "Open Promote Students Page"
        )

        verify_promote_students_page(driver)

        add_step(
            steps,
            driver,
            "Verify Promote Students Page"
        )

        selected_course = page.select_from_course()

        selected_from_sem = page.select_from_semester()

        selected_to_sem = page.select_to_semester()

        add_step(
            steps,
            driver,
            "Fill Promote Students Form",
            "PASS",
            reason=(
                f"Course: {selected_course}, "
                f"From Semester: {selected_from_sem}, "
                f"To Semester: {selected_to_sem}"
            )
        )

        page.click_search()

        page.wait_page_ready()

        add_step(
            steps,
            driver,
            "Click Search Button"
        )

        wait_for_student_list(driver)

        add_step(
            steps,
            driver,
            "Load Students List"
        )

        first_student_row_text = (
            page.get_first_student_row_text()
        )

        add_step(
            steps,
            driver,
            "Verify First Student Row",
            "PASS",
            reason=f"First row found: {first_student_row_text}"
        )

        selected_student_row_text = (
            page.select_first_student_checkbox()
        )

        add_step(
            steps,
            driver,
            "Select First Student Checkbox",
            "PASS",
            reason=f"Selected student row: {selected_student_row_text}"
        )

        verify_first_student_selected(driver)

        add_step(
            steps,
            driver,
            "Verify Student Selected"
        )

        page.click_promote()

        add_step(
            steps,
            driver,
            "Click Promote Button"
        )

        page.click_confirmation_popup()

        add_step(
            steps,
            driver,
            "Handle Confirmation Popup"
        )

        page.wait_for_promoted_successfully()

        add_step(
            steps,
            driver,
            "Verify Promoted Successfully Message"
        )

    except Exception as e:
        error_reason = str(e).strip()

        if not error_reason:
            error_reason = (
                "No detailed error message returned."
            )

        error_reason = (
            f"{type(e).__name__}: {error_reason}"
        )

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

        pytest.fail(error_reason)

    finally:
        create_pdf_report(
            "Promote_Students_Test_Report",
            steps
        )
# tests/test_discount_scholarship.py

from pages.discount_scholarship_page import (
    DiscountScholarshipPage
)

import pytest
import random
import time

from selenium import webdriver

from selenium.common.exceptions import (
    StaleElementReferenceException
)

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import (
    WebDriverWait
)

from selenium.webdriver.support import (
    expected_conditions as EC
)

from utils.screenshot import (
    take_screenshot
)

from utils.pdf_report import (
    create_pdf_report
)


LOGIN_URL = (
    "https://devanttest.in/hlc_test/#/auth/login"
)

DISCOUNT_SCHOLARSHIP_URL = (
    "https://devanttest.in/hlc_test/#/fees-collection/discount"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

RANDOM_NUMBER = random.randint(1000, 9999)

SCHOLARSHIP_CODE = (
    f"DISC{RANDOM_NUMBER}"
)

AMOUNT = str(
    6000 + RANDOM_NUMBER
)

EDIT_AMOUNT = str(
    7000 + RANDOM_NUMBER
)

DESCRIPTION = (
    f"Test Discount Description {RANDOM_NUMBER}"
)

EDIT_DESCRIPTION = (
    f"Updated Discount Description {RANDOM_NUMBER}"
)


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()

    driver.maximize_window()

    yield driver

    driver.quit()


def add_step(
        steps,
        driver,
        name,
        status="PASS",
        reason=""
):
    image_path = ""

    try:
        image_path = take_screenshot(
            driver,
            name.lower().replace(
                " ",
                "_"
            )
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
        "//*[contains(text(),'required') "
        "or contains(text(),'Required') "
        "or contains(text(),'invalid') "
        "or contains(text(),'Invalid')]"
    )

    visible_errors = []

    for error in errors:
        try:
            if (
                    error.is_displayed()
                    and error.text.strip()
            ):
                visible_errors.append(
                    error.text.strip()
                )

        except StaleElementReferenceException:
            continue

    assert len(visible_errors) == 0, (
        f"Validation error found: "
        f"{visible_errors}"
    )


def wait_for_table_or_validation(
        driver,
        timeout=30
):
    end_time = time.time() + timeout

    while time.time() < end_time:
        try:
            rows = driver.find_elements(
                By.XPATH,
                "//table//tbody//tr"
            )

            for row in rows:
                try:
                    if (
                            row.is_displayed()
                            and row.text.strip()
                    ):
                        return True

                except StaleElementReferenceException:
                    continue

        except StaleElementReferenceException:
            pass

        time.sleep(1)

    raise AssertionError(
        "Discount Scholarship table "
        "not loaded."
    )


def verify_exact_table_row_added(
        driver,
        expected_values,
        timeout=35
):
    expected_values = [
        str(value).lower().strip()
        for value in expected_values
        if str(value).strip()
    ]

    end_time = time.time() + timeout

    while time.time() < end_time:
        try:
            rows = driver.find_elements(
                By.XPATH,
                "//table//tbody//tr"
            )

            for row in rows:
                row_text = " ".join(
                    row.text.lower().split()
                )

                if all(
                        value in row_text
                        for value
                        in expected_values
                ):
                    return True

        except StaleElementReferenceException:
            pass

        time.sleep(1)

    table_text = ""

    try:
        table_text = driver.find_element(
            By.XPATH,
            "//table//tbody"
        ).text

    except Exception:
        table_text = (
            driver.find_element(
                By.XPATH,
                "//body"
            ).text
        )

    raise AssertionError(
        f"Expected row not found. "
        f"Expected values: "
        f"{expected_values}. "
        f"Actual table/body text: "
        f"{table_text}"
    )


def verify_exact_table_row_deleted(
        driver,
        deleted_values,
        timeout=30
):
    deleted_values = [
        str(value).lower().strip()
        for value in deleted_values
        if str(value).strip()
    ]

    end_time = time.time() + timeout

    while time.time() < end_time:
        try:
            rows = driver.find_elements(
                By.XPATH,
                "//table//tbody//tr"
            )

            deleted_row_found = False

            for row in rows:
                try:
                    row_text = " ".join(
                        row.text.lower().split()
                    )

                    if all(
                            value in row_text
                            for value
                            in deleted_values
                    ):
                        deleted_row_found = True
                        break

                except StaleElementReferenceException:
                    continue

            if not deleted_row_found:
                return True

        except StaleElementReferenceException:
            pass

        time.sleep(1)

    raise AssertionError(
        f"Deleted row still visible: "
        f"{deleted_values}"
    )


def fill_discount_scholarship_form(page):
    page.scroll_page_top()

    selected_course = (
        page.select_course()
    )

    selected_type = (
        page.select_type()
    )

    page.enter_scholarship_code(
        SCHOLARSHIP_CODE
    )

    page.enter_amount(
        AMOUNT
    )

    page.enter_description(
        DESCRIPTION
    )

    selected_grant_semester = (
        page.select_grant_semester()
    )

    selected_student = (
        page.select_first_student_checkbox()
    )

    return (
        selected_course,
        selected_type,
        selected_grant_semester,
        selected_student
    )


def edit_discount_scholarship_form(page):
    page.scroll_page_top()

    page.enter_amount(
        EDIT_AMOUNT
    )

    page.enter_description(
        EDIT_DESCRIPTION
    )


def test_discount_scholarship_add_edit_delete_flow(
        driver
):
    steps = []

    wait = WebDriverWait(
        driver,
        30
    )

    try:
        page = DiscountScholarshipPage(
            driver
        )

        driver.get(
            LOGIN_URL
        )

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//body"
                )
            )
        )

        add_step(
            steps,
            driver,
            "Open Login Page"
        )

        page.login(
            EMAIL,
            PASSWORD
        )

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//body"
                )
            )
        )

        add_step(
            steps,
            driver,
            "Login Successfully"
        )

        driver.get(
            DISCOUNT_SCHOLARSHIP_URL
        )

        wait.until(
            EC.presence_of_element_located(
                page.COURSE
            )
        )

        add_step(
            steps,
            driver,
            "Open Discount Scholarship Page"
        )

        (
            SELECTED_COURSE,
            SELECTED_TYPE,
            SELECTED_GRANT_SEMESTER,
            SELECTED_STUDENT
        ) = fill_discount_scholarship_form(
            page
        )

        add_step(
            steps,
            driver,
            "Fill Discount Scholarship Form",
            reason=(
                f"Course: "
                f"{SELECTED_COURSE}, "
                f"Type: "
                f"{SELECTED_TYPE}, "
                f"Scholarship Code: "
                f"{SCHOLARSHIP_CODE}, "
                f"Semester: "
                f"{SELECTED_GRANT_SEMESTER}, "
                f"Student: "
                f"{SELECTED_STUDENT}"
            )
        )

        page.click_submit()

        wait.until(
            EC.presence_of_element_located(
                page.YES_SAVE_BUTTON
            )
        )

        add_step(
            steps,
            driver,
            "Open Save Confirmation Popup"
        )

        page.confirm_save()

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//table//tbody//tr"
                )
            )
        )

        add_step(
            steps,
            driver,
            "Confirm Save Discount Scholarship"
        )

        verify_no_validation_error(
            driver
        )

        wait_for_table_or_validation(
            driver
        )

        try:
            page.go_to_last_page()

        except Exception:
            pass

        page.enter_search_or_filter(
            SCHOLARSHIP_CODE
        )

        time.sleep(2)

        add_step(
            steps,
            driver,
            "Search Added Scholarship Code"
        )

        verify_exact_table_row_added(
            driver,
            [
                SCHOLARSHIP_CODE,
                AMOUNT,
                SELECTED_TYPE
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Discount Scholarship Added"
        )

        page.click_edit_for_exact_row(
            [SCHOLARSHIP_CODE]
        )

        wait.until(
            EC.presence_of_element_located(
                page.AMOUNT
            )
        )

        add_step(
            steps,
            driver,
            "Click Edit Button"
        )

        edit_discount_scholarship_form(
            page
        )

        add_step(
            steps,
            driver,
            "Edit Discount Scholarship Form"
        )

        page.click_update()

        wait.until(
            EC.presence_of_element_located(
                page.YES_UPDATE_BUTTON
            )
        )

        add_step(
            steps,
            driver,
            "Open Update Confirmation Popup"
        )

        page.confirm_update()

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//table//tbody//tr"
                )
            )
        )

        add_step(
            steps,
            driver,
            "Confirm Update Discount Scholarship"
        )

        verify_no_validation_error(
            driver
        )

        wait_for_table_or_validation(
            driver
        )

        try:
            page.go_to_last_page()

        except Exception:
            pass

        page.enter_search_or_filter(
            SCHOLARSHIP_CODE
        )

        time.sleep(2)

        add_step(
            steps,
            driver,
            "Search Updated Scholarship Code"
        )

        verify_exact_table_row_added(
            driver,
            [
                SCHOLARSHIP_CODE,
                EDIT_AMOUNT,
                SELECTED_TYPE
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Discount Scholarship Updated"
        )

        page.click_delete_for_exact_row(
            [SCHOLARSHIP_CODE]
        )

        add_step(
            steps,
            driver,
            "Click Delete Button"
        )

        page.scroll_page_bottom()

        page.confirm_delete()

        time.sleep(2)

        add_step(
            steps,
            driver,
            "Confirm Delete"
        )

        page.enter_search_or_filter(
            SCHOLARSHIP_CODE
        )

        time.sleep(2)

        verify_exact_table_row_deleted(
            driver,
            [
                SCHOLARSHIP_CODE,
                EDIT_AMOUNT
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Discount Scholarship Deleted"
        )

    except Exception as e:
        error_reason = str(e).strip()

        if not error_reason:
            error_reason = (
                "No detailed Selenium "
                "error returned."
            )

        error_reason = (
            f"{type(e).__name__}: "
            f"{error_reason}"
        )

        try:
            add_step(
                steps,
                driver,
                f"Test Failed "
                f"{RANDOM_NUMBER}",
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
        create_pdf_report(
            "Discount_Scholarship_Test_Report",
            steps
        )
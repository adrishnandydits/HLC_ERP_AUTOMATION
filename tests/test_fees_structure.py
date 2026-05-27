# # tests/test_fees_structure.py
#
# from pages.fees_structure_page import FeesStructurePage
#
# import pytest
# import time
#
# from selenium import webdriver
# from selenium.common.exceptions import StaleElementReferenceException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# from utils.screenshot import take_screenshot
# from utils.pdf_report import create_pdf_report
#
#
# LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
#
# FEES_STRUCTURE_URL = (
#     "https://devanttest.in/hlc_test/#/fees-collection/fees-structure"
# )
#
# EMAIL = "admin@admin.com"
# PASSWORD = "12345678"
#
# LAST_DATE = "13-05-2026"
#
# FEES_TYPE_1 = "Admission fees"
#
# AMOUNT_1 = "4525"
#
# TOTAL_AMOUNT = AMOUNT_1
#
#
# @pytest.fixture()
# def driver():
#     driver = webdriver.Chrome()
#
#     driver.maximize_window()
#
#     yield driver
#
#     driver.quit()
#
#
# def add_step(steps, driver, name, status="PASS", reason=""):
#     image_path = ""
#
#     try:
#         image_path = take_screenshot(
#             driver,
#             name.lower().replace(" ", "_")
#         )
#
#     except Exception:
#         image_path = ""
#
#     steps.append({
#         "name": name,
#         "status": status,
#         "reason": reason,
#         "image": image_path
#     })
#
#
# def verify_no_validation_error(driver):
#     errors = driver.find_elements(
#         By.XPATH,
#         "//*[contains(text(),'required') "
#         "or contains(text(),'Required') "
#         "or contains(text(),'invalid') "
#         "or contains(text(),'Invalid')]"
#     )
#
#     visible_errors = []
#
#     for error in errors:
#         try:
#             if error.is_displayed() and error.text.strip():
#                 visible_errors.append(error.text.strip())
#
#         except StaleElementReferenceException:
#             continue
#
#     assert len(visible_errors) == 0, (
#         f"Validation error found: {visible_errors}"
#     )
#
#
# def verify_fees_structure_page(driver):
#     page_text = " ".join(
#         driver.find_element(
#             By.XPATH,
#             "//body"
#         ).text.lower().split()
#     )
#
#     assert "fees structure" in page_text
#     assert "add fees structure" in page_text
#     assert "select course" in page_text
#     assert "semester" in page_text
#     assert "last date" in page_text
#     assert "fees type" in page_text
#     assert "amount" in page_text
#     assert "show fees structure" in page_text
#
#     return True
#
#
# def wait_for_table_or_validation(driver, timeout=25):
#     end_time = time.time() + timeout
#
#     while time.time() < end_time:
#         try:
#             rows = driver.find_elements(
#                 By.XPATH,
#                 "//table//tbody//tr"
#             )
#
#             for row in rows:
#                 try:
#                     if row.is_displayed() and row.text.strip():
#                         return True
#
#                 except StaleElementReferenceException:
#                     continue
#
#         except StaleElementReferenceException:
#             pass
#
#         time.sleep(1)
#
#     raise AssertionError(
#         "Fees Structure table/result was not loaded."
#     )
#
#
# def fill_base_fees_structure_form(page):
#     page.scroll_page_top()
#
#     selected_course = page.select_course()
#
#     selected_semester = page.select_semester()
#
#     page.enter_last_date(LAST_DATE)
#
#     return selected_course, selected_semester
#
#
# def add_fee_rows(page):
#     selected_type_1 = page.add_fees_type_amount(
#         FEES_TYPE_1,
#         AMOUNT_1
#     )
#
#     page.wait_for_added_fee_type_row(
#         [
#             selected_type_1,
#             AMOUNT_1
#         ]
#     )
#
#     return selected_type_1
#
#
# def verify_added_fees_rows(driver):
#     page_text = " ".join(
#         driver.find_element(
#             By.XPATH,
#             "//body"
#         ).text.lower().split()
#     )
#
#     expected_values = [
#         FEES_TYPE_1.lower(),
#         AMOUNT_1.lower(),
#         TOTAL_AMOUNT.lower()
#     ]
#
#     missing_values = []
#
#     for value in expected_values:
#         if value not in page_text:
#             missing_values.append(value)
#
#     assert len(missing_values) == 0, (
#         f"Added fees rows not verified. "
#         f"Missing: {missing_values}"
#     )
#
#     return True
#
#
# def verify_show_fees_structure_result(
#         driver,
#         selected_semester
# ):
#     page_text = " ".join(
#         driver.find_element(
#             By.XPATH,
#             "//body"
#         ).text.lower().split()
#     )
#
#     expected_values = [
#         FEES_TYPE_1.lower(),
#         selected_semester.lower(),
#         TOTAL_AMOUNT.lower()
#     ]
#
#     missing_values = []
#
#     for value in expected_values:
#         if value not in page_text:
#             missing_values.append(value)
#
#     assert len(missing_values) == 0, (
#         f"Show Fees Structure result not verified. "
#         f"Missing: {missing_values}"
#     )
#
#     return True
#
#
# def test_fees_structure_add_save_show_edit_flow(driver):
#     steps = []
#
#     wait = WebDriverWait(driver, 20)
#
#     try:
#         page = FeesStructurePage(driver)
#
#         driver.get(LOGIN_URL)
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Open Login Page"
#         )
#
#         page.login(EMAIL, PASSWORD)
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Login Successfully"
#         )
#
#         driver.get(FEES_STRUCTURE_URL)
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Open Fees Structure Page"
#         )
#
#         verify_fees_structure_page(driver)
#
#         add_step(
#             steps,
#             driver,
#             "Verify Fees Structure Page"
#         )
#
#         SELECTED_COURSE, SELECTED_SEMESTER = (
#             fill_base_fees_structure_form(page)
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Fill Base Form",
#             "PASS",
#             reason=(
#                 f"Course: {SELECTED_COURSE}, "
#                 f"Semester: {SELECTED_SEMESTER}"
#             )
#         )
#
#         SELECTED_TYPE_1 = add_fee_rows(page)
#
#         add_step(
#             steps,
#             driver,
#             "Add Fees Type Row",
#             "PASS",
#             reason=(
#                 f"{SELECTED_TYPE_1}: {AMOUNT_1}"
#             )
#         )
#
#         verify_added_fees_rows(driver)
#
#         add_step(
#             steps,
#             driver,
#             "Verify Added Fees Row"
#         )
#
#         page.click_save()
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Click Save Button"
#         )
#
#         verify_no_validation_error(driver)
#
#         page.scroll_page_bottom()
#
#         SHOW_SELECTED_COURSE = (
#             page.select_show_course()
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Select Course In Show Section",
#             "PASS",
#             reason=f"Course: {SHOW_SELECTED_COURSE}"
#         )
#
#         page.click_search()
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Click Search Button"
#         )
#
#         wait_for_table_or_validation(driver)
#
#         add_step(
#             steps,
#             driver,
#             "Load Show Fees Structure List"
#         )
#
#         verify_show_fees_structure_result(
#             driver,
#             SELECTED_SEMESTER
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Verify Saved Fees Structure"
#         )
#
#         page.click_edit_for_exact_show_row(
#             [
#                 SELECTED_SEMESTER,
#                 FEES_TYPE_1
#             ]
#         )
#
#         wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, "//body")
#             )
#         )
#
#         add_step(
#             steps,
#             driver,
#             "Click Edit Button"
#         )
#
#     except Exception as e:
#         error_reason = f"{type(e).__name__}: {str(e)}"
#
#         try:
#             add_step(
#                 steps,
#                 driver,
#                 "Test Failed",
#                 "FAIL",
#                 reason=error_reason
#             )
#
#         except Exception:
#             pass
#
#         raise e
#
#     finally:
#         create_pdf_report(
#             "Fees_Structure_Test_Report",
#             steps
#         )


# tests/test_fees_structure.py

from pages.fees_structure_page import (
    FeesStructurePage
)

import pytest
import time

# tests/test_fees_structure.py

from pages.fees_structure_page import FeesStructurePage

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

FEES_STRUCTURE_URL = (
    "https://devanttest.in/hlc_test/#/fees-collection/fees-structure"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

LAST_DATE = "13-05-2026"

FEES_TYPE_1 = "Admission fees"
UPDATED_FEES_TYPE = "Tution fees"

AMOUNT_1 = "4525"
UPDATED_AMOUNT = "6500"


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
        "//*[contains(text(),'required') "
        "or contains(text(),'Required') "
        "or contains(text(),'invalid') "
        "or contains(text(),'Invalid')]"
    )

    visible_errors = []

    for error in errors:
        try:
            if error.is_displayed() and error.text.strip():
                visible_errors.append(error.text.strip())

        except StaleElementReferenceException:
            continue

    assert len(visible_errors) == 0, (
        f"Validation error found: {visible_errors}"
    )


def verify_text_present(driver, values):
    page_text = " ".join(
        driver.find_element(
            By.XPATH,
            "//body"
        ).text.lower().split()
    )

    missing = []

    for value in values:
        if value.lower() not in page_text:
            missing.append(value)

    assert len(missing) == 0, (
        f"Missing values: {missing}"
    )


def test_fees_structure_full_flow(driver):
    steps = []

    wait = WebDriverWait(driver, 20)

    try:
        page = FeesStructurePage(driver)

        driver.get(LOGIN_URL)

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        add_step(
            steps,
            driver,
            "Open Login Page"
        )

        page.login(EMAIL, PASSWORD)

        add_step(
            steps,
            driver,
            "Login Successfully"
        )

        driver.get(FEES_STRUCTURE_URL)

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        add_step(
            steps,
            driver,
            "Open Fees Structure Page"
        )

        page.scroll_page_top()

        SELECTED_COURSE = page.select_course()

        SELECTED_SEMESTER = page.select_semester()

        page.enter_last_date(LAST_DATE)

        add_step(
            steps,
            driver,
            "Fill Base Form",
            reason=(
                f"Course: {SELECTED_COURSE}, "
                f"Semester: {SELECTED_SEMESTER}"
            )
        )

        page.add_fees_type_amount(
            FEES_TYPE_1,
            AMOUNT_1
        )

        page.wait_for_added_fee_type_row(
            [
                FEES_TYPE_1,
                AMOUNT_1
            ]
        )

        add_step(
            steps,
            driver,
            "Add Fees Type"
        )

        page.click_save()

        add_step(
            steps,
            driver,
            "Click Save Button"
        )

        verify_no_validation_error(driver)

        page.scroll_page_bottom()

        page.select_show_course()

        page.click_search()

        add_step(
            steps,
            driver,
            "Search Saved Fees Structure"
        )

        verify_text_present(
            driver,
            [
                FEES_TYPE_1,
                AMOUNT_1
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Saved Fees Structure"
        )

        page.click_edit_for_exact_show_row(
            [
                SELECTED_SEMESTER,
                FEES_TYPE_1
            ]
        )

        add_step(
            steps,
            driver,
            "Click Edit Button"
        )

        # page.select_fees_type(
        #     UPDATED_FEES_TYPE
        # )
        #
        # page.enter_amount(
        #     UPDATED_AMOUNT
        # )
        #
        # add_step(
        #     steps,
        #     driver,
        #     "Update Fees Type And Amount",
        #     reason=(
        #         f"Updated Fees Type: {UPDATED_FEES_TYPE}, "
        #         f"Updated Amount: {UPDATED_AMOUNT}"
        #     )
        # )
        #
        # page.click_update()


        page.select_fees_type(
            UPDATED_FEES_TYPE
        )

        page.enter_amount(
            UPDATED_AMOUNT
        )

        add_step(
            steps,
            driver,
            "Update Fees Type And Amount",
            reason=(
                f"Updated Fees Type: {UPDATED_FEES_TYPE}, "
                f"Updated Amount: {UPDATED_AMOUNT}"
            )
        )

        # IMPORTANT
        # Re-add updated row before update save

        page.click_add()

        page.wait_for_added_fee_type_row(
            [
                UPDATED_FEES_TYPE,
                UPDATED_AMOUNT
            ],
            timeout=25
        )

        add_step(
            steps,
            driver,
            "Add Updated Fees Row"
        )

        page.click_update()

        add_step(
            steps,
            driver,
            "Click Update Button"
        )

        verify_no_validation_error(driver)

        page.scroll_page_bottom()

        page.select_show_course()

        page.click_search()

        add_step(
            steps,
            driver,
            "Search Updated Fees Structure"
        )

        verify_text_present(
            driver,
            [
                UPDATED_FEES_TYPE,
                UPDATED_AMOUNT
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Updated Fees Structure"
        )

        page.delete_saved_fees_structure(
            [
                SELECTED_SEMESTER,
                UPDATED_FEES_TYPE
            ]
        )

        add_step(
            steps,
            driver,
            "Delete Updated Fees Structure"
        )

        page.wait_for_fee_row_removed(
            UPDATED_FEES_TYPE
        )

        add_step(
            steps,
            driver,
            "Verify Fees Structure Deleted"
        )

    except Exception as e:
        error_reason = f"{type(e).__name__}: {str(e)}"

        try:
            add_step(
                steps,
                driver,
                "Test Failed",
                "FAIL",
                reason=error_reason
            )

        except Exception:
            pass

        raise e

    finally:
        create_pdf_report(
            "Fees_Structure_Test_Report",
            steps
        )
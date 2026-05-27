# from pages.upload_certificate_page import UploadCertificatePage
#
# import pytest
# import time
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# from utils.screenshot import take_screenshot
# from utils.pdf_report import create_pdf_report
#
#
# LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
# UPLOAD_CERTIFICATE_URL = "https://devanttest.in/hlc_test/#/student-information/upload-certificates"
#
# EMAIL = "admin@admin.com"
# PASSWORD = "12345678"
#
# COURSE = "5-year B.A.LL.B"
# SEMESTER = "Sem 1"
# CERTIFICATE_TYPE = "Test"
#
#
# @pytest.fixture()
# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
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
#         "//*[contains(text(),'required') or contains(text(),'Required') or contains(text(),'invalid') or contains(text(),'Invalid')]"
#     )
#
#     visible_errors = [
#         error.text.strip()
#         for error in errors
#         if error.is_displayed() and error.text.strip()
#     ]
#
#     assert len(visible_errors) == 0, f"Validation error found: {visible_errors}"
#
#
# def wait_for_table_or_validation(driver, timeout=25):
#     end_time = time.time() + timeout
#
#     while time.time() < end_time:
#         rows = driver.find_elements(By.XPATH, "//table//tbody//tr")
#
#         if len(rows) > 0:
#             return True
#
#         errors = driver.find_elements(
#             By.XPATH,
#             "//*[contains(text(),'required') or contains(text(),'Required') or contains(text(),'invalid') or contains(text(),'Invalid')]"
#         )
#
#         visible_errors = [
#             error.text.strip()
#             for error in errors
#             if error.is_displayed() and error.text.strip()
#         ]
#
#         if visible_errors:
#             raise AssertionError(
#                 f"Validation error found after submit: {visible_errors}"
#             )
#
#         no_data = driver.find_elements(
#             By.XPATH,
#             "//*[contains(normalize-space(),'No Data') or contains(normalize-space(),'No Record') or contains(normalize-space(),'No records')]"
#         )
#
#         if any(element.is_displayed() for element in no_data):
#             raise AssertionError(
#                 "Upload certificate data was not found. "
#                 "After clicking Submit, the certificate table is showing No Data."
#             )
#
#         time.sleep(1)
#
#     raise AssertionError(
#         "Upload certificate table was not loaded. "
#         "After clicking Submit, no row appeared. "
#         "Please check whether certificate data exists for the selected Course, Semester and Certificate Type."
#     )
#
#
# # def verify_table_headers(driver):
# #     header_text = " ".join(
# #         driver.find_element(By.XPATH, "//table//thead").text.lower().split()
# #     )
# #
# #     expected_headers = [
# #         "student",
# #         "download"
# #     ]
# #
# #     for header in expected_headers:
# #         assert header in header_text, (
# #             f"Expected upload certificate table header not found: {header}. "
# #             f"Actual header text: {header_text}"
# #         )
# #
# #     return True
# def verify_table_headers(driver):
#     header_text = " ".join(
#         driver.find_element(
#             By.XPATH,
#             "//table//thead"
#         ).text.lower().split()
#     )
#
#     expected_headers = [
#         "name",
#         "gender",
#         "date of birth",
#         "mobile no.",
#         "action",
#         "status"
#     ]
#
#     missing_headers = []
#
#     for header in expected_headers:
#         if header not in header_text:
#             missing_headers.append(header)
#
#     assert len(missing_headers) == 0, (
#         f"Expected upload certificate headers missing: "
#         f"{missing_headers}. "
#         f"Actual header text: {header_text}"
#     )
#
#     return True
#
#
# def verify_table_has_rows(driver):
#     rows = driver.find_elements(By.XPATH, "//table//tbody//tr")
#
#     assert len(rows) > 0, (
#         "Upload Certificate table has no rows. "
#         "Please check selected Course, Semester and Certificate Type."
#     )
#
#     return True
#
#
# def verify_page_contains_selected_values(driver, expected_values):
#     page_text = " ".join(driver.find_element(By.XPATH, "//body").text.lower().split())
#
#     for value in expected_values:
#         assert str(value).lower() in page_text, (
#             f"Expected value not found on Upload Certificate page: {value}. "
#             f"Actual page text contains: {page_text[:500]}"
#         )
#
#     return True
#
#
# def verify_any_student_row_found(driver):
#     rows = driver.find_elements(By.XPATH, "//table//tbody//tr")
#
#     assert len(rows) > 0, "Upload Certificate table body is empty."
#
#     first_row_text = " ".join(rows[0].text.split())
#
#     assert first_row_text != "", "First Upload Certificate row text is empty."
#
#     return first_row_text
#
#
# def fill_upload_certificate_form(page):
#     selected_course = page.select_course()
#     selected_semester = page.select_semester()
#     selected_certificate_type = page.select_certificate_type()
#
#     return selected_course, selected_semester, selected_certificate_type
#
#
# def test_upload_certificate_search_download_flow(driver):
#     steps = []
#     wait = WebDriverWait(driver, 20)
#
#     try:
#         page = UploadCertificatePage(driver)
#
#         driver.get(LOGIN_URL)
#         wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
#         add_step(steps, driver, "Open Login Page")
#
#         page.enter_text(page.EMAIL, EMAIL)
#         add_step(steps, driver, "Enter Email")
#
#         page.enter_text(page.PASSWORD, PASSWORD)
#         add_step(steps, driver, "Enter Password")
#
#         page.click(page.LOGIN_BUTTON)
#         wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
#         add_step(steps, driver, "Click Login Button")
#
#         driver.get(UPLOAD_CERTIFICATE_URL)
#         wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
#
#         assert "upload-certificates" in driver.current_url.lower()
#
#         add_step(steps, driver, "Open Upload Certificate Page")
#
#         SELECTED_COURSE, SELECTED_SEMESTER, SELECTED_CERTIFICATE_TYPE = fill_upload_certificate_form(page)
#         add_step(steps, driver, "Fill Upload Certificate Filter")
#
#         page.click_submit()
#         wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
#         add_step(steps, driver, "Click Submit Button")
#
#         verify_no_validation_error(driver)
#
#         wait_for_table_or_validation(driver, timeout=25)
#         add_step(steps, driver, "Load Upload Certificate List")
#
#         verify_table_headers(driver)
#         add_step(steps, driver, "Verify Upload Certificate Table Headers")
#
#         verify_table_has_rows(driver)
#         add_step(steps, driver, "Verify Upload Certificate Table Data")
#
#         # first_row_text = verify_any_student_row_found(driver)
#         # add_step(steps, driver, "Verify Any Student Certificate Row")
#         #
#         # first_student_name = first_row_text.split()[1] if len(first_row_text.split()) > 1 else first_row_text
#
#         first_row = driver.find_element(
#             By.XPATH,
#             "//table//tbody//tr[1]"
#         )
#
#         cells = first_row.find_elements(By.XPATH, ".//td")
#
#         assert len(cells) >= 2, (
#             "Upload Certificate first row does not contain enough columns."
#         )
#
#         first_student_name = cells[1].text.strip()
#
#         assert first_student_name != "", (
#             "Student name is empty in Upload Certificate row."
#         )
#
#         page.enter_search_or_filter(first_student_name)
#         add_step(steps, driver, "Search Or Filter Student Certificate")
#
#         verify_table_has_rows(driver)
#         add_step(steps, driver, "Verify Filtered Certificate Row")
#
#         page.click_download_for_exact_row([first_student_name])
#         wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
#         add_step(steps, driver, "Click Download Button For Certificate Row")
#
#         verify_page_contains_selected_values(
#             driver,
#             [
#                 SELECTED_COURSE,
#                 SELECTED_SEMESTER
#             ]
#         )
#         add_step(steps, driver, "Verify Selected Course And Semester On Page")
#
#     except Exception as e:
#         error_reason = str(e).strip()
#
#         if not error_reason:
#             error_reason = "No detailed error message returned by Selenium."
#
#         error_reason = f"{type(e).__name__}: {error_reason}"
#
#         try:
#             add_step(
#                 steps,
#                 driver,
#                 "Test Failed",
#                 "FAIL",
#                 reason=error_reason
#             )
#         except Exception:
#             steps.append({
#                 "name": "Test Failed",
#                 "status": "FAIL",
#                 "reason": error_reason,
#                 "image": ""
#             })
#
#         raise e
#
#     finally:
#         create_pdf_report("Upload_Certificate_Test_Report", steps)

from pages.upload_certificate_page import UploadCertificatePage

import pytest
import time
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"

UPLOAD_CERTIFICATE_URL = (
    "https://devanttest.in/hlc_test/#/student-information/upload-certificates"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

COURSE = "5-year B.A.LL.B"
SEMESTER = "Sem 1"
CERTIFICATE_TYPE = "Certificate"

TEST_FILE_PATH = r"C:\Users\LENOVO\Downloads\Test.png"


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

    visible_errors = [
        error.text.strip()
        for error in errors
        if error.is_displayed() and error.text.strip()
    ]

    assert len(visible_errors) == 0, (
        f"Validation error found: {visible_errors}"
    )


def wait_for_table_or_validation(driver, timeout=25):
    end_time = time.time() + timeout

    while time.time() < end_time:
        rows = driver.find_elements(
            By.XPATH,
            "//table//tbody//tr"
        )

        visible_rows = [
            row
            for row in rows
            if row.is_displayed() and row.text.strip()
        ]

        if len(visible_rows) > 0:
            return True

        errors = driver.find_elements(
            By.XPATH,
            "//*[contains(text(),'required') "
            "or contains(text(),'Required') "
            "or contains(text(),'invalid') "
            "or contains(text(),'Invalid')]"
        )

        visible_errors = [
            error.text.strip()
            for error in errors
            if error.is_displayed() and error.text.strip()
        ]

        if visible_errors:
            raise AssertionError(
                f"Validation error found after submit: "
                f"{visible_errors}"
            )

        no_data = driver.find_elements(
            By.XPATH,
            "//*[contains(normalize-space(),'No Data') "
            "or contains(normalize-space(),'No Record') "
            "or contains(normalize-space(),'No records')]"
        )

        if any(element.is_displayed() for element in no_data):
            raise AssertionError(
                "Upload certificate data was not found. "
                "After clicking Submit, "
                "the certificate table is showing No Data."
            )

        time.sleep(1)

    raise AssertionError(
        "Upload certificate table was not loaded. "
        "After clicking Submit, no row appeared."
    )


def verify_table_headers(driver):
    header_text = " ".join(
        driver.find_element(
            By.XPATH,
            "//table//thead"
        ).text.lower().split()
    )

    expected_headers = [
        "name",
        "gender",
        "date of birth",
        "mobile",
        "action",
        "status"
    ]

    missing_headers = []

    for header in expected_headers:
        if header not in header_text:
            missing_headers.append(header)

    assert len(missing_headers) == 0, (
        f"Expected upload certificate headers missing: "
        f"{missing_headers}. "
        f"Actual header text: {header_text}"
    )

    return True


def verify_table_has_rows(driver):
    rows = driver.find_elements(
        By.XPATH,
        "//table//tbody//tr"
    )

    visible_rows = [
        row
        for row in rows
        if row.is_displayed() and row.text.strip()
    ]

    assert len(visible_rows) > 0, (
        "Upload Certificate table has no rows."
    )

    return True


def verify_page_contains_selected_values(driver, expected_values):
    page_text = " ".join(
        driver.find_element(
            By.XPATH,
            "//body"
        ).text.lower().split()
    )

    for value in expected_values:
        assert str(value).lower() in page_text, (
            f"Expected value not found on Upload Certificate page: "
            f"{value}"
        )

    return True


def fill_upload_certificate_form(page):
    selected_course = page.select_course()

    selected_semester = page.select_semester()

    selected_certificate_type = (
        page.select_certificate_type()
    )

    return (
        selected_course,
        selected_semester,
        selected_certificate_type
    )


def test_upload_certificate_search_download_flow(driver):
    steps = []

    wait = WebDriverWait(driver, 20)

    try:
        page = UploadCertificatePage(driver)

        assert os.path.exists(TEST_FILE_PATH), (
            f"Test upload file not found: {TEST_FILE_PATH}"
        )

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

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        add_step(
            steps,
            driver,
            "Click Login Button"
        )

        driver.get(UPLOAD_CERTIFICATE_URL)

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        assert (
            "upload-certificates"
            in driver.current_url.lower()
        )

        add_step(
            steps,
            driver,
            "Open Upload Certificate Page"
        )

        (
            SELECTED_COURSE,
            SELECTED_SEMESTER,
            SELECTED_CERTIFICATE_TYPE
        ) = fill_upload_certificate_form(page)

        add_step(
            steps,
            driver,
            "Fill Upload Certificate Filter"
        )

        page.click_submit()

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        add_step(
            steps,
            driver,
            "Click Submit Button"
        )

        verify_no_validation_error(driver)

        wait_for_table_or_validation(
            driver,
            timeout=25
        )

        add_step(
            steps,
            driver,
            "Load Upload Certificate List"
        )

        verify_table_headers(driver)

        add_step(
            steps,
            driver,
            "Verify Upload Certificate Table Headers"
        )

        verify_table_has_rows(driver)

        add_step(
            steps,
            driver,
            "Verify Upload Certificate Table Data"
        )

        first_row = driver.find_element(
            By.XPATH,
            "//table//tbody//tr[1]"
        )

        cells = first_row.find_elements(
            By.XPATH,
            ".//td"
        )

        assert len(cells) >= 2, (
            "Upload Certificate first row "
            "does not contain enough columns."
        )

        first_student_name = " ".join(
            cells[1].text.strip().split()
        )

        print("Selected Student:", first_student_name)

        assert first_student_name != "", (
            "Student name is empty "
            "in Upload Certificate row."
        )

        page.enter_search_or_filter(
            first_student_name
        )

        time.sleep(2)

        filtered_row = page.get_exact_row_by_values(
            [first_student_name]
        )

        assert filtered_row is not None, (
            f"Searched student not found: "
            f"{first_student_name}"
        )

        add_step(
            steps,
            driver,
            "Search Or Filter Student Certificate"
        )

        verify_table_has_rows(driver)

        add_step(
            steps,
            driver,
            "Verify Filtered Certificate Row"
        )

        page.upload_certificate_for_exact_row(
            expected_values=[first_student_name],
            file_path=TEST_FILE_PATH
        )

        add_step(
            steps,
            driver,
            "Upload Certificate File"
        )

        try:
            page.verify_upload_success()

            add_step(
                steps,
                driver,
                "Verify Upload Success Message"
            )

        except Exception:
            print(
                "No success popup found, "
                "continuing with status verification."
            )

        time.sleep(3)

        page.verify_row_status_updated(
            [first_student_name]
        )

        add_step(
            steps,
            driver,
            "Verify Certificate Upload Status"
        )

        page.click_download_for_exact_row(
            expected_values=[first_student_name]
        )

        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//body")
            )
        )

        add_step(
            steps,
            driver,
            "Click Download Button For Certificate Row"
        )

        verify_page_contains_selected_values(
            driver,
            [
                SELECTED_COURSE,
                SELECTED_SEMESTER
            ]
        )

        add_step(
            steps,
            driver,
            "Verify Selected Course And Semester On Page"
        )

    except Exception as e:
        error_reason = str(e).strip()

        if not error_reason:
            error_reason = (
                "No detailed error message returned by Selenium."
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

        raise e

    finally:
        create_pdf_report(
            "Upload_Certificate_Test_Report",
            steps
        )
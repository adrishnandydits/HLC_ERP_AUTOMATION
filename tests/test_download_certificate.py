from pages.download_certificate_page import DownloadCertificatePage

import pytest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
DOWNLOAD_CERTIFICATE_URL = "https://devanttest.in/hlc_test/#/student-information/download-certificates"

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

STUDENT = "RAJBIR HALDER"
CERTIFICATE_TYPE = "Test"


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

    visible_errors = [
        error.text.strip()
        for error in errors
        if error.is_displayed() and error.text.strip()
    ]

    assert len(visible_errors) == 0, f"Validation error found: {visible_errors}"


def verify_download_certificate_page(driver):
    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "download certificate" in page_text, (
        "Download Certificate page heading was not found."
    )

    assert "select student" in page_text, (
        "Select Student field was not found on Download Certificate page."
    )

    assert "select certificate type" in page_text, (
        "Select Certificate Type field was not found on Download Certificate page."
    )

    return True


def verify_selected_values(driver, selected_student, selected_certificate_type):
    student_select_element = driver.find_element(
        By.XPATH,
        "//label[contains(normalize-space(),'Select Student')]/following::select[1]"
    )

    certificate_type_select_element = driver.find_element(
        By.XPATH,
        "//label[contains(normalize-space(),'Select Certificate Type')]/following::select[1]"
    )

    selected_student_text = Select(student_select_element).first_selected_option.text.strip()
    selected_certificate_type_text = Select(certificate_type_select_element).first_selected_option.text.strip()

    assert selected_student.lower() in selected_student_text.lower(), (
        f"Selected student mismatch. "
        f"Expected: {selected_student}, Actual: {selected_student_text}"
    )

    assert selected_certificate_type.lower() in selected_certificate_type_text.lower(), (
        f"Selected certificate type mismatch. "
        f"Expected: {selected_certificate_type}, Actual: {selected_certificate_type_text}"
    )

    return True


def wait_for_submit_response_or_validation(driver, timeout=20):
    end_time = time.time() + timeout

    while time.time() < end_time:
        errors = driver.find_elements(
            By.XPATH,
            "//*[contains(text(),'required') or contains(text(),'Required') or contains(text(),'invalid') or contains(text(),'Invalid')]"
        )

        visible_errors = [
            error.text.strip()
            for error in errors
            if error.is_displayed() and error.text.strip()
        ]

        if visible_errors:
            raise AssertionError(
                f"Validation error found after submit: {visible_errors}"
            )

        no_data_elements = driver.find_elements(
            By.XPATH,
            "//*[contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no data') "
            "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no record') "
            "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no records') "
            "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'not found') "
            "or contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'data not found')]"
        )

        visible_no_data = [
            element.text.strip()
            for element in no_data_elements
            if element.is_displayed() and element.text.strip()
        ]

        if visible_no_data:
            raise AssertionError(
                f"No data found after submit. Message shown: {visible_no_data}"
            )

        result_elements = driver.find_elements(
            By.XPATH,
            "//table//tbody//tr "
            "| //iframe "
            "| //embed "
            "| //object "
            "| //button[contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'download')] "
            "| //a[contains(translate(normalize-space(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'download')]"
        )

        visible_results = [
            element
            for element in result_elements
            if element.is_displayed()
        ]

        if len(visible_results) > 0:
            return True

        time.sleep(1)

    raise AssertionError(
        "Download Certificate result was not loaded. "
        "After clicking Submit, no table row, PDF preview, object, iframe, embed, or download result appeared."
    )


def verify_still_on_download_certificate_page(driver):
    current_url = driver.current_url.lower()

    assert "download-certificates" in current_url, (
        f"Page redirected unexpectedly. "
        f"Expected to stay on Download Certificate page. "
        f"Actual URL: {driver.current_url}"
    )

    page_text = " ".join(
        driver.find_element(By.XPATH, "//body").text.lower().split()
    )

    assert "download certificate" in page_text, (
        "After submit, Download Certificate page content was not found."
    )

    assert "certificate-types" not in current_url, (
        f"Unexpected redirect to Certificate Types page. Actual URL: {driver.current_url}"
    )

    return True


def fill_download_certificate_form(page):
    selected_student = page.select_student()
    selected_certificate_type = page.select_certificate_type()

    return selected_student, selected_certificate_type


def test_download_certificate_flow(driver):
    steps = []
    wait = WebDriverWait(driver, 20)

    try:
        page = DownloadCertificatePage(driver)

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

        driver.get(DOWNLOAD_CERTIFICATE_URL)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))

        assert "download-certificates" in driver.current_url.lower()

        add_step(steps, driver, "Open Download Certificate Page")

        verify_download_certificate_page(driver)
        add_step(steps, driver, "Verify Download Certificate Page")

        SELECTED_STUDENT, SELECTED_CERTIFICATE_TYPE = fill_download_certificate_form(page)
        add_step(steps, driver, "Fill Download Certificate Form")

        verify_selected_values(
            driver,
            SELECTED_STUDENT,
            SELECTED_CERTIFICATE_TYPE
        )
        add_step(steps, driver, "Verify Selected Student And Certificate Type")

        page.click_submit()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Submit Button")

        verify_no_validation_error(driver)

        wait_for_submit_response_or_validation(driver, timeout=20)
        add_step(steps, driver, "Verify Certificate Result Loaded")

        verify_still_on_download_certificate_page(driver)
        add_step(steps, driver, "Verify Page Did Not Redirect")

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
        create_pdf_report("Download_Certificate_Test_Report", steps)
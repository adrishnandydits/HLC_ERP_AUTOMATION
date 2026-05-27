# tests/test_assign_semester_teacher.py

from pages.assign_semester_teacher_page import (
    AssignSemesterTeacherPage
)

import pytest
import time

from selenium import webdriver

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

ASSIGN_TEACHER_URL = (
    "https://devanttest.in/hlc_test/"
    "#/academics/assign-semester-teacher"
)

EMAIL = "admin@admin.com"

PASSWORD = "12345678"

TEACHER_NAME = "Dr. Samit Kumar Maity Datta"

UPDATED_TEACHER_NAME = "Dr. Pratim Sarkar"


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

    steps.append({

        "name": name,

        "status": status,

        "reason": reason,

        "image": take_screenshot(
            driver,
            name.lower().replace(" ", "_")
        )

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

        if error.is_displayed()
        and error.text.strip()

    ]

    assert len(visible_errors) == 0, (

        f"Validation error found: "
        f"{visible_errors}"

    )


def verify_teacher_added(
        driver,
        teacher_name,
        timeout=40
):

    teacher_name = teacher_name.lower().strip()

    end_time = time.time() + timeout

    while time.time() < end_time:

        try:

            body_text = " ".join(

                driver.find_element(
                    By.TAG_NAME,
                    "body"
                ).text.lower().split()

            )

            if teacher_name in body_text:
                return True

        except Exception:
            pass

        time.sleep(1)

    raise AssertionError(
        f"Teacher not found: {teacher_name}"
    )


def verify_teacher_deleted(
        driver,
        teacher_name,
        timeout=40
):

    teacher_name = teacher_name.lower().strip()

    end_time = time.time() + timeout

    while time.time() < end_time:

        try:

            body_text = " ".join(

                driver.find_element(
                    By.TAG_NAME,
                    "body"
                ).text.lower().split()

            )

            if teacher_name not in body_text:
                return True

        except Exception:
            pass

        time.sleep(1)

    raise AssertionError(
        f"Teacher still exists: {teacher_name}"
    )


def test_assign_semester_teacher_crud(driver):

    steps = []

    wait = WebDriverWait(driver, 20)

    try:

        page = AssignSemesterTeacherPage(driver)

        # -------------------------------------------------
        # OPEN LOGIN PAGE
        # -------------------------------------------------

        driver.get(LOGIN_URL)

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        add_step(
            steps,
            driver,
            "Open Login Page"
        )

        # -------------------------------------------------
        # LOGIN
        # -------------------------------------------------

        page.login(
            EMAIL,
            PASSWORD
        )

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        add_step(
            steps,
            driver,
            "Login Successful"
        )

        # -------------------------------------------------
        # OPEN PAGE
        # -------------------------------------------------

        driver.get(
            ASSIGN_TEACHER_URL
        )

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        add_step(
            steps,
            driver,
            "Open Assign Semester Teacher Page"
        )

        # -------------------------------------------------
        # SELECT COURSE
        # -------------------------------------------------

        selected_course = (
            page.select_course()
        )

        add_step(
            steps,
            driver,
            f"Select Course {selected_course}"
        )

        # -------------------------------------------------
        # SELECT SEMESTER
        # -------------------------------------------------

        selected_semester = (
            page.select_semester()
        )

        add_step(
            steps,
            driver,
            f"Select Semester {selected_semester}"
        )

        # IMPORTANT WAIT
        time.sleep(3)

        # -------------------------------------------------
        # SELECT TEACHER
        # -------------------------------------------------

        page.select_teacher_chip(
            TEACHER_NAME
        )

        add_step(
            steps,
            driver,
            "Select Teacher"
        )

        # -------------------------------------------------
        # CLICK SAVE
        # -------------------------------------------------

        page.click_save()

        add_step(
            steps,
            driver,
            "Click Submit Button"
        )

        # -------------------------------------------------
        # CONFIRM SAVE
        # -------------------------------------------------

        page.confirm_save()

        add_step(
            steps,
            driver,
            "Confirm Save"
        )

        verify_no_validation_error(
            driver
        )

        # -------------------------------------------------
        # VERIFY ASSIGNED
        # -------------------------------------------------

        page.wait_for_assigned_teacher_result([
            TEACHER_NAME
        ])

        add_step(
            steps,
            driver,
            "Verify Teacher Assigned"
        )

        # -------------------------------------------------
        # CLICK EDIT
        # -------------------------------------------------

        page.click_edit_button()

        add_step(
            steps,
            driver,
            "Click Edit Button"
        )

        time.sleep(2)

        # -------------------------------------------------
        # UPDATE TEACHER
        # -------------------------------------------------

        page.update_teacher(
            TEACHER_NAME,
            UPDATED_TEACHER_NAME
        )

        add_step(
            steps,
            driver,
            "Update Teacher"
        )

        # -------------------------------------------------
        # SAVE UPDATE
        # -------------------------------------------------

        page.click_save()

        add_step(
            steps,
            driver,
            "Click Update Button"
        )

        # -------------------------------------------------
        # CONFIRM UPDATE
        # -------------------------------------------------

        page.confirm_save()

        add_step(
            steps,
            driver,
            "Confirm Update"
        )

        # -------------------------------------------------
        # VERIFY UPDATED
        # -------------------------------------------------

        verify_teacher_added(
            driver,
            UPDATED_TEACHER_NAME
        )

        add_step(
            steps,
            driver,
            "Verify Teacher Updated"
        )

        # -------------------------------------------------
        # DELETE
        # -------------------------------------------------

        page.click_delete_button()

        add_step(
            steps,
            driver,
            "Click Delete Button"
        )

        # -------------------------------------------------
        # CONFIRM DELETE
        # -------------------------------------------------

        page.confirm_delete()

        add_step(
            steps,
            driver,
            "Confirm Delete"
        )

        # -------------------------------------------------
        # VERIFY DELETE
        # -------------------------------------------------

        verify_teacher_deleted(
            driver,
            UPDATED_TEACHER_NAME
        )

        add_step(
            steps,
            driver,
            "Verify Teacher Deleted"
        )

    except Exception as e:

        error_reason = str(e).strip()

        if not error_reason:

            error_reason = (
                "No detailed Selenium "
                "error message found."
            )

        error_reason = (
            f"{type(e).__name__}: "
            f"{error_reason}"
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
            "Assign_Semester_Teacher_Test_Report",
            steps
        )
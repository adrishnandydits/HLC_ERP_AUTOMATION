from pages.group_page import GroupPage

import pytest
import random
import time

from selenium import webdriver

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"

GROUP_URL = (
    "https://devanttest.in/hlc_test/#/student-information/group"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

RANDOM_NUMBER = random.randint(1000, 9999)

GROUP_NAME = f"Test Group {RANDOM_NUMBER}"

EDIT_GROUP_NAME = f"Updated Group {RANDOM_NUMBER}"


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


def test_group_add_edit_delete_flow(driver):
    steps = []

    try:
        page = GroupPage(driver)

        # ---------------- LOGIN ----------------
        driver.get(LOGIN_URL)

        page.login(
            EMAIL,
            PASSWORD
        )

        time.sleep(2)

        # ---------------- NAVIGATE ----------------
        driver.get(GROUP_URL)

        time.sleep(3)

        # ---------------- ADD GROUP ----------------
        page.enter_name(GROUP_NAME)

        page.click_submit()

        time.sleep(3)

        page.get_exact_row_by_values(
            [GROUP_NAME]
        )

        add_step(
            steps,
            driver,
            "Group Added Verified"
        )

        # ---------------- EDIT GROUP ----------------
        page.click_edit_for_exact_row(
            [GROUP_NAME]
        )

        time.sleep(2)

        page.enter_name(
            EDIT_GROUP_NAME
        )

        page.click_update()

        time.sleep(3)

        page.get_exact_row_by_values(
            [EDIT_GROUP_NAME]
        )

        add_step(
            steps,
            driver,
            "Group Updated Verified"
        )

        # ---------------- DELETE GROUP ----------------
        page.click_delete_for_exact_row(
            [EDIT_GROUP_NAME]
        )

        time.sleep(2)

        page.confirm_delete()

        time.sleep(3)

        deleted = False

        try:
            page.get_exact_row_by_values(
                [EDIT_GROUP_NAME]
            )

        except AssertionError:
            deleted = True

        assert deleted, (
            "Row still exists after delete"
        )

        add_step(
            steps,
            driver,
            "Group Deleted Verified"
        )

        # ---------------- SUCCESS REPORT ----------------
        add_step(
            steps,
            driver,
            "Test Completed Successfully"
        )

    except Exception as e:
        error_reason = (
            str(e).strip()
            or "No detailed error message returned."
        )

        add_step(
            steps,
            driver,
            "Test Failed",
            "FAIL",
            reason=(
                f"{type(e).__name__}: "
                f"{error_reason}"
            )
        )

        raise e

    finally:
        create_pdf_report(
            "Group_Test_Report",
            steps
        )
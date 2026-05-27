from pages.franchise_page import FranchisePage

import pytest
import random

from selenium import webdriver

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"

FRANCHISE_URL = (
    "https://devanttest.in/hlc_test/#/others/franchise"
)

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

RANDOM_NUMBER = random.randint(1000, 9999)

FRANCHISE_NAME = (
    f"Test Franchise {RANDOM_NUMBER}"
)

EDIT_FRANCHISE_NAME = (
    f"Updated Franchise {RANDOM_NUMBER}"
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


def verify_row_exists(page, values):
    row = page.get_exact_row_by_values(values)

    assert row is not None, (
        f"Row not found for values: {values}"
    )


def verify_row_deleted(page, values):
    deleted = False

    try:
        page.get_exact_row_by_values(values)

    except AssertionError:
        deleted = True

    assert deleted, (
        f"Row still exists after delete: {values}"
    )


def test_franchise_add_edit_delete_flow(driver):
    steps = []

    try:
        page = FranchisePage(driver)

        # ================= LOGIN =================

        driver.get(LOGIN_URL)

        page.login(
            EMAIL,
            PASSWORD
        )

        add_step(
            steps,
            driver,
            "Login Successful"
        )

        # ================= NAVIGATE =================

        driver.get(FRANCHISE_URL)

        add_step(
            steps,
            driver,
            "Navigated To Franchise Page"
        )

        # ================= ADD FRANCHISE =================

        page.enter_name(
            FRANCHISE_NAME
        )

        page.click_submit()

        verify_row_exists(
            page,
            [FRANCHISE_NAME]
        )

        add_step(
            steps,
            driver,
            "Franchise Added Verified"
        )

        # ================= EDIT FRANCHISE =================

        page.click_edit_for_exact_row(
            [FRANCHISE_NAME]
        )

        page.enter_name(
            EDIT_FRANCHISE_NAME
        )

        page.click_update()

        verify_row_exists(
            page,
            [EDIT_FRANCHISE_NAME]
        )

        add_step(
            steps,
            driver,
            "Franchise Updated Verified"
        )

        # ================= DELETE FRANCHISE =================

        page.click_delete_for_exact_row(
            [EDIT_FRANCHISE_NAME]
        )

        page.confirm_delete()

        verify_row_deleted(
            page,
            [EDIT_FRANCHISE_NAME]
        )

        add_step(
            steps,
            driver,
            "Franchise Deleted Verified"
        )

        # ================= FINAL SUCCESS =================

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

        raise

    finally:

        create_pdf_report(
            "Franchise_Test_Report",
            steps
        )
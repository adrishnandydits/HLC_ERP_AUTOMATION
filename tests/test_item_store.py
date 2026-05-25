from pages.item_store_page import ItemStorePage

import pytest
import time
import random
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report


LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
ITEM_STORE_URL = "https://devanttest.in/hlc_test/#/inventory/item-store"

EMAIL = "admin@admin.com"
PASSWORD = "12345678"


def generate_random_item_store_data():
    random_number = random.randint(100000, 999999)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    return {
        "store_name": f"store room auto {random_number}",
        "stock_code": f"comp {timestamp}",
        "description": f"testing auto {random_number}"
    }


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def add_step(steps, driver, name, status="PASS"):
    steps.append({
        "name": name,
        "status": status,
        "image": take_screenshot(driver, name.lower().replace(" ", "_"))
    })


def get_row_text(row):
    return " ".join(row.text.lower().split())


def verify_no_validation_error(driver):
    errors = driver.find_elements(
        By.XPATH,
        "//*[contains(text(),'required') or contains(text(),'Required')]"
    )

    visible_errors = [
        error.text
        for error in errors
        if error.is_displayed() and error.text.strip()
    ]

    assert len(visible_errors) == 0, (
        f"Validation error found: {visible_errors}"
    )


def find_exact_table_row(driver, expected_values, timeout=20):
    expected_values = [
        str(value).lower().strip()
        for value in expected_values
    ]

    end_time = time.time() + timeout

    while time.time() < end_time:
        rows = driver.find_elements(By.XPATH, "//table//tbody//tr")

        for row in rows:
            row_text = get_row_text(row)

            if all(value in row_text for value in expected_values):
                return row

        time.sleep(1)

    table_text = ""

    try:
        table_text = driver.find_element(By.XPATH, "//table//tbody").text
    except Exception:
        table_text = ""

    raise AssertionError(
        f"Exact item store row not found. "
        f"Expected values: {expected_values}. "
        f"Actual table text: {table_text}"
    )


def verify_exact_table_row_added(driver, expected_values):
    find_exact_table_row(driver, expected_values, timeout=20)
    return True


def click_action_for_exact_row(driver, expected_values, action_name):
    row = find_exact_table_row(driver, expected_values, timeout=20)

    action_icon = row.find_element(
        By.XPATH,
        f".//mat-icon[normalize-space()='{action_name}']"
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        action_icon
    )

    time.sleep(0.5)

    try:
        action_icon.click()
    except Exception:
        driver.execute_script(
            """
            const icon = arguments[0];
            const clickable = icon.closest('button, a') || icon;
            clickable.click();
            """,
            action_icon
        )

    time.sleep(1.5)


def verify_exact_table_row_deleted(driver, deleted_values, timeout=20):
    deleted_values = [
        str(value).lower().strip()
        for value in deleted_values
    ]

    end_time = time.time() + timeout

    while time.time() < end_time:
        rows = driver.find_elements(By.XPATH, "//table//tbody//tr")

        found_deleted_row = False

        for row in rows:
            row_text = get_row_text(row)

            if all(value in row_text for value in deleted_values):
                found_deleted_row = True
                break

        if not found_deleted_row:
            return True

        time.sleep(1)

    table_text = ""

    try:
        table_text = driver.find_element(By.XPATH, "//table//tbody").text
    except Exception:
        table_text = ""

    raise AssertionError(
        f"Deleted item store row still found after waiting. "
        f"Deleted values: {deleted_values}. "
        f"Actual table text: {table_text}"
    )


def test_item_store_add_edit_delete_flow(driver):
    steps = []
    wait = WebDriverWait(driver, 20)

    item_data = generate_random_item_store_data()
    updated_item_data = generate_random_item_store_data()

    try:
        page = ItemStorePage(driver)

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

        driver.get(ITEM_STORE_URL)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))

        assert "item-store" in driver.current_url.lower()

        add_step(steps, driver, "Open Item Store Page")

        page.enter_name(item_data["store_name"])
        add_step(steps, driver, "Enter Random Store Name")

        page.enter_item_stock_code(item_data["stock_code"])
        add_step(steps, driver, "Enter Random Item Stock Code")

        page.enter_description(item_data["description"])
        add_step(steps, driver, "Enter Random Description")

        page.click_submit()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Submit Button")

        verify_no_validation_error(driver)

        verify_exact_table_row_added(
            driver,
            [
                item_data["store_name"],
                item_data["stock_code"]
            ]
        )
        add_step(steps, driver, "Verify Exact Random Item Store Added")

        click_action_for_exact_row(
            driver,
            [
                item_data["store_name"],
                item_data["stock_code"]
            ],
            "edit"
        )
        wait.until(EC.presence_of_element_located(page.UPDATE_BUTTON))
        add_step(steps, driver, "Click Edit Button For Exact Added Row")

        page.enter_name(updated_item_data["store_name"])
        add_step(steps, driver, "Edit Store Name With Random Value")

        page.enter_item_stock_code(updated_item_data["stock_code"])
        add_step(steps, driver, "Edit Item Stock Code With Random Value")

        page.enter_description(updated_item_data["description"])
        add_step(steps, driver, "Edit Description With Random Value")

        page.click_update()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Update Button")

        verify_no_validation_error(driver)

        verify_exact_table_row_added(
            driver,
            [
                updated_item_data["store_name"],
                updated_item_data["stock_code"]
            ]
        )
        add_step(steps, driver, "Verify Exact Item Store Updated")

        click_action_for_exact_row(
            driver,
            [
                updated_item_data["store_name"],
                updated_item_data["stock_code"]
            ],
            "delete"
        )

        wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(text(),'Confirmation') "
                    "or contains(text(),'delete') "
                    "or contains(text(),'Delete')]"
                )
            )
        )
        add_step(steps, driver, "Click Delete Button For Exact Updated Row")

        page.confirm_delete()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))

        time.sleep(3)

        add_step(steps, driver, "Confirm Delete")

        verify_exact_table_row_deleted(
            driver,
            [
                updated_item_data["store_name"],
                updated_item_data["stock_code"]
            ],
            timeout=20
        )
        add_step(steps, driver, "Verify Exact Item Store Deleted")

    except Exception as e:
        add_step(steps, driver, "Test Failed", "FAIL")
        raise e

    finally:
        create_pdf_report("Item_Store_Test_Report", steps)
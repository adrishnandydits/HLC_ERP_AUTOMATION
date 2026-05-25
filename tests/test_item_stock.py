from pages.item_stock_page import ItemStockPage

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.screenshot import take_screenshot
from utils.pdf_report import create_pdf_report

LOGIN_URL = "https://devanttest.in/hlc_test/#/auth/login"
ITEM_STOCK_URL = "https://devanttest.in/hlc_test/#/inventory/item-stock"

EMAIL = "admin@admin.com"
PASSWORD = "12345678"

ITEM_NAME = "test item"
SUPPLIER_NAME = "Test supplier"
STORE_NAME = "Test Store"
PRICE = "34"
QUANTITY = "43"
DATE_VALUE = "05-05-2026"
DESCRIPTION = "testing"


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


def verify_no_validation_error(driver):
    errors = driver.find_elements(
        By.XPATH,
        "//*[contains(text(),'required') or contains(text(),'Required')]"
    )

    visible_errors = [
        error.text for error in errors
        if error.is_displayed() and error.text.strip()
    ]

    assert len(visible_errors) == 0, f"Validation error found: {visible_errors}"


def verify_exact_table_row_added(driver, expected_values):
    rows = driver.find_elements(By.XPATH, "//table//tbody//tr")
    assert len(rows) > 0, "No item stock record added. Table body is empty."

    expected_values = [
        str(value).lower().strip()
        for value in expected_values
    ]

    for row in rows:
        row_text = " ".join(row.text.lower().split())

        if all(value in row_text for value in expected_values):
            return True

    table_text = driver.find_element(By.XPATH, "//table//tbody").text

    raise AssertionError(
        f"Exact item stock row not found. "
        f"Expected values: {expected_values}. "
        f"Actual table text: {table_text}"
    )


def verify_exact_table_row_deleted(driver, deleted_values):
    rows = driver.find_elements(By.XPATH, "//table//tbody//tr")

    if len(rows) == 0:
        return True

    deleted_values = [
        str(value).lower().strip()
        for value in deleted_values
    ]

    for row in rows:
        row_text = " ".join(row.text.lower().split())

        assert not all(value in row_text for value in deleted_values), (
            f"Deleted item stock row still found. "
            f"Deleted values: {deleted_values}. "
            f"Row text: {row.text}"
        )

    return True


def test_item_stock_add_edit_delete_flow(driver):
    steps = []
    wait = WebDriverWait(driver, 20)

    try:
        page = ItemStockPage(driver)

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

        driver.get(ITEM_STOCK_URL)
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        assert "item-stock" in driver.current_url.lower()
        add_step(steps, driver, "Open Item Stock Page")

        page.select_item_category()
        add_step(steps, driver, "Select Item Category")

        page.select_item()
        add_step(steps, driver, "Select Item")

        page.select_supplier()
        add_step(steps, driver, "Select Supplier")

        page.select_store()
        add_step(steps, driver, "Select Store")

        page.enter_quantity(QUANTITY)
        add_step(steps, driver, "Enter Quantity")

        page.enter_date(DATE_VALUE)
        add_step(steps, driver, "Enter Date")

        page.enter_purchase_price(PRICE)
        add_step(steps, driver, "Enter Purchase Price")

        page.enter_description(DESCRIPTION)
        add_step(steps, driver, "Enter Description")

        page.click_submit()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Submit Button")

        verify_no_validation_error(driver)
        verify_exact_table_row_added(
            driver,
            [ITEM_NAME, SUPPLIER_NAME, STORE_NAME, PRICE, QUANTITY]
        )
        add_step(steps, driver, "Verify Item Stock Added")

        page.click_edit()
        wait.until(EC.presence_of_element_located(page.UPDATE_BUTTON))
        add_step(steps, driver, "Click Edit Button")

        page.select_item_category()
        add_step(steps, driver, "Edit Select Item Category")

        page.select_item()
        add_step(steps, driver, "Edit Select Item")

        page.select_supplier()
        add_step(steps, driver, "Edit Select Supplier")

        page.select_store()
        add_step(steps, driver, "Edit Select Store")

        page.enter_quantity(QUANTITY)
        add_step(steps, driver, "Edit Quantity")

        page.enter_date(DATE_VALUE)
        add_step(steps, driver, "Edit Date")

        page.enter_purchase_price(PRICE)
        add_step(steps, driver, "Edit Purchase Price")

        page.enter_description(DESCRIPTION)
        add_step(steps, driver, "Edit Description")

        page.click_update()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Click Update Button")

        verify_no_validation_error(driver)
        verify_exact_table_row_added(
            driver,
            [ITEM_NAME, SUPPLIER_NAME, STORE_NAME, PRICE, QUANTITY]
        )
        add_step(steps, driver, "Verify Item Stock Updated")

        page.click_delete()
        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(),'Confirmation') or contains(text(),'delete')]")
            )
        )
        add_step(steps, driver, "Click Delete Button")

        page.confirm_delete()
        wait.until(EC.presence_of_element_located((By.XPATH, "//body")))
        add_step(steps, driver, "Confirm Delete")

        verify_exact_table_row_deleted(
            driver,
            [ITEM_NAME, SUPPLIER_NAME, STORE_NAME, PRICE, QUANTITY]
        )
        add_step(steps, driver, "Verify Item Stock Deleted")

    except Exception as e:
        add_step(steps, driver, "Test Failed", "FAIL")
        raise e

    finally:
        create_pdf_report("Item_Stock_Test_Report", steps)
#TEST A4

import uuid

from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:5000"
PRODUCTS_URL = f"{BASE_URL}/ui/products"

# column positions in the products table
COL_NAME, COL_SKU, COL_PRICE, COL_QTY = 1, 2, 3, 4


def unique_sku():
    # each test makes its own product
    return f"E2E-{uuid.uuid4().hex[:8]}"


def fill_product_form(page: Page, name, sku, price="3.50", qty="8"):
    page.goto(PRODUCTS_URL)
    page.get_by_label("Name").fill(name)
    page.get_by_label("SKU").fill(sku)
    page.get_by_label("Unit Price").fill(price)
    page.get_by_label("Quantity on Hand").fill(qty)


def add_product(page: Page, name, sku, price="3.50", qty="8"):
    fill_product_form(page, name, sku, price, qty)
    page.get_by_role("button", name="Add Product").click()


def product_row(page: Page, sku):
    return page.locator("tr", has_text=sku)


# Scenario 1: add a product, then remove it 

def test_add_then_remove_product(page: Page):
    sku = unique_sku()

    # Add
    add_product(page, "Needoh", sku, price="3.50", qty="8")
    row = product_row(page, sku)
    expect(row).to_have_count(1)
    cells = row.locator("td")
    expect(cells.nth(COL_NAME)).to_have_text("Needoh")
    expect(cells.nth(COL_SKU)).to_have_text(sku)
    expect(cells.nth(COL_PRICE)).to_have_text("3.5")
    expect(cells.nth(COL_QTY)).to_have_text("8")

    # Remove
    row.get_by_role("button", name="Delete").click()
    expect(product_row(page, sku)).to_have_count(0)

    # Still gone after a page reload
    page.goto(PRODUCTS_URL)
    expect(product_row(page, sku)).to_have_count(0)


# Scenario 2: blank name is rejected 

def test_add_product_with_blank_name_is_rejected(page: Page):
    sku = unique_sku()
    fill_product_form(page, "", sku)     
    page.get_by_role("button", name="Add Product").click()

    expect(page).to_have_url(PRODUCTS_URL)
    assert page.get_by_label("Name").evaluate("el => el.validity.valueMissing")
    page.goto(PRODUCTS_URL)
    expect(product_row(page, sku)).to_have_count(0)


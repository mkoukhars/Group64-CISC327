from playwright.sync_api import Page, expect


SUPPLIER_NAME = "Meow Supplier"
SUPPLIER_EMAIL = "meow@catio.com"


def test_a4_add_supplier(page: Page):
    """Workflow 1: Add Meow Supplier."""

    page.goto("http://127.0.0.1:5000/ui/suppliers")

    # Clean up old copies from previous test runs.
    existing_rows = page.get_by_role("row").filter(
        has_text=SUPPLIER_EMAIL
    )

    while existing_rows.count() > 0:
        existing_rows.first.get_by_role(
            "button", name="Delete"
        ).click()

    # Add Meow Supplier.
    page.get_by_label("Name").fill(SUPPLIER_NAME)
    page.get_by_label("Contact Email").fill(SUPPLIER_EMAIL)
    page.get_by_role("button", name="Add Supplier").click()

    supplier_row = page.get_by_role("row").filter(
        has_text=SUPPLIER_EMAIL
    )

    expect(supplier_row).to_have_count(1)
    expect(supplier_row).to_contain_text(SUPPLIER_NAME)


def test_a4_remove_supplier(page: Page):
    """Workflow 2: Delete the Meow Supplier added by the first test."""

    page.goto("http://127.0.0.1:5000/ui/suppliers")

    # Find the supplier created by the first test.
    supplier_row = page.get_by_role("row").filter(
        has_text=SUPPLIER_EMAIL
    )

    expect(supplier_row).to_have_count(1)
    expect(supplier_row).to_contain_text(SUPPLIER_NAME)

    # Delete that same supplier.
    supplier_row.get_by_role("button", name="Delete").click()

    expect(
        page.get_by_role("row").filter(
            has_text=SUPPLIER_EMAIL
        )
    ).to_have_count(0)

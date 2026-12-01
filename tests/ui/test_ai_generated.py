import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.regression
def test_ai_sort_products_by_name_ascending(page):
    """Verify products are sorted alphabetically from A to Z."""
    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    home.sort_by("name,asc")
    expect(home.sorting_completed).to_be_visible()

    names = home.product_names.all_inner_texts()

    assert names == sorted(names, key=str.casefold), (
        f"Products are not sorted alphabetically: {names}"
    )

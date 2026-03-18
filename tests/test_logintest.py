from playwright.sync_api import Page, expect
import pytest

@pytest.mark.E1
def test_case1(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()
    expect(page.locator(".app_logo")).to_have_text("Swag Labs")

@pytest.mark.E2
def test_case2(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()
    expect(page.locator("//h3[@data-test='error']")).to_be_visible()
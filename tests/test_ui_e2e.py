import re
from playwright.sync_api import Page, expect

def test_home_title(page: Page):
    # Assume the app is running at port 8000
    page.goto("http://127.0.0.1:8000/")
    expect(page).to_have_title(re.compile("Universal Media Catalog"))

def test_navigation(page: Page):
    page.goto("http://127.0.0.1:8000/")
    
    # Check default active tab
    expect(page.locator("#view-catalog")).to_be_visible()
    
    # Click Scanner tab
    page.click("#tab-scanner")
    expect(page.locator("#view-scanner")).to_be_visible()
    expect(page.locator("#view-catalog")).not_to_be_visible()
    
    # Click Catalog tab
    page.click("#tab-catalog")
    expect(page.locator("#view-catalog")).to_be_visible()

def test_scanner_mocked(page: Page):
    page.goto("http://127.0.0.1:8000/")
    page.click("#tab-scanner")

    # Mock the pick-folder endpoint
    page.route("**/api/system/pick-folder", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body='{"path": "C:/Mock/Source/Path"}'
    ))

    # Click Browse for Source
    page.click("button[onclick=\"pickFolder('scanPath')\"]")
    
    # Verify input is populated
    expect(page.locator("#scanPath")).to_have_value("C:/Mock/Source/Path")

def test_filters(page: Page):
    page.goto("http://127.0.0.1:8000/")
    
    # Select Video type logic
    # (Since actual DB might be empty, we just check if the UI elements exist and don't crash)
    page.select_option("#typeFilter", "Video")
    expect(page.locator("#typeFilter")).to_have_value("Video")

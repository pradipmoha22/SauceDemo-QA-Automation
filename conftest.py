
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright


@pytest.fixture
def page(request):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        yield page

        # Capture screenshot when test fails
        if hasattr(request.node, "rep_call"):
            if request.node.rep_call.failed:

                screenshot_dir = Path("reports/screenshots")
                screenshot_dir.mkdir(parents=True, exist_ok=True)

                screenshot_path = (
                    screenshot_dir /
                    f"{request.node.name}.png"
                )

                page.screenshot(path=str(screenshot_path))

                print(f"\nScreenshot saved: {screenshot_path}")

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)

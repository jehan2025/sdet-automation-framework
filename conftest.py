import os
import pytest
from utils.driver_factory import create_driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def driver(request):
    driver = create_driver()
    yield driver
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        os.makedirs("reports/screenshots", exist_ok=True)
        driver.save_screenshot(f"reports/screenshots/{request.node.name}.png")
    driver.quit()

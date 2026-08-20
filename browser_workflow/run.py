"""Command-line entry point for the local Selenium demonstration."""

import logging

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from browser_workflow.config import Settings
from browser_workflow.demo_server import serve_demo
from browser_workflow.pages import DashboardPage, LoginPage


def build_driver(headless: bool) -> webdriver.Chrome:
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1200")
    options.add_argument("--disable-notifications")
    return webdriver.Chrome(options=options)


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    settings = Settings.from_env()
    driver = build_driver(settings.headless)
    try:
        with serve_demo() as demo_url:
            logging.info("Opening isolated local dashboard")
            LoginPage(driver, settings.timeout_seconds).open(demo_url).continue_as_demo_user()
            dashboard = DashboardPage(driver, settings.timeout_seconds).wait_until_ready()
            dashboard.open_growth_overview().select_region(settings.region).generate_report()
            evidence = settings.artifact_dir / "workflow-complete.png"
            dashboard.save_evidence(evidence)
            logging.info("Workflow completed; evidence saved to %s", evidence)
        return 0
    finally:
        driver.quit()


if __name__ == "__main__":
    raise SystemExit(main())

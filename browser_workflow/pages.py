"""Page objects for the fictional business dashboard."""

from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    def __init__(self, driver: WebDriver, timeout: int) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> "LoginPage":
        self.driver.get(url)
        self.wait.until(conditions.visibility_of_element_located((By.ID, "demo-user")))
        return self

    def continue_as_demo_user(self) -> None:
        user_field = self.driver.find_element(By.ID, "demo-user")
        user_field.clear()
        user_field.send_keys("demo.user@example.invalid")
        self.driver.find_element(By.ID, "continue-button").click()


class DashboardPage:
    def __init__(self, driver: WebDriver, timeout: int) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_until_ready(self) -> "DashboardPage":
        self.wait.until(conditions.visibility_of_element_located((By.ID, "dashboard")))
        return self

    def open_growth_overview(self) -> "DashboardPage":
        card = self.wait.until(
            conditions.element_to_be_clickable((By.CSS_SELECTOR, "[data-card='growth-overview']"))
        )
        card.click()
        self.wait.until(conditions.text_to_be_present_in_element((By.ID, "panel-title"), "Growth"))
        return self

    def select_region(self, region: str) -> "DashboardPage":
        Select(self.driver.find_element(By.ID, "region-filter")).select_by_visible_text(region)
        self.wait.until(conditions.text_to_be_present_in_element((By.ID, "active-region"), region))
        return self

    def generate_report(self) -> "DashboardPage":
        self.driver.find_element(By.ID, "generate-report").click()
        self.wait.until(
            conditions.text_to_be_present_in_element((By.ID, "report-status"), "Report ready")
        )
        return self

    def save_evidence(self, target: Path) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)
        self.driver.save_screenshot(str(target))

import json
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

BASE_URL = "http://127.0.0.1:5000"

options = Options()
options.binary_location = "/usr/bin/google-chrome"
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1365,900")

driver = None

try:
    driver = webdriver.Chrome(options=options)

    # Test homepage and feature flag
    driver.get(BASE_URL)
    title = driver.find_element(By.ID, "app-title").text
    status = driver.find_element(By.ID, "feature-status")
    enabled = status.get_attribute("data-enabled")

    assert title in ("Classic Dashboard", "New Dashboard")
    assert enabled in ("true", "false")

    expected_title = "New Dashboard" if enabled == "true" else "Classic Dashboard"
    assert title == expected_title
    print("PASS: Homepage and feature flag verified")

    # Capture browser evidence
    Path("evidence").mkdir(exist_ok=True)
    driver.save_screenshot("evidence/selenium-homepage.png")

    # Test health endpoint
    driver.get(BASE_URL + "/health")
    health = json.loads(driver.find_element(By.TAG_NAME, "body").text)
    assert health["status"] == "healthy"
    print("PASS: Health endpoint verified")

    # Test feature flag API
    driver.get(BASE_URL + "/api/flags")
    flags = json.loads(driver.find_element(By.TAG_NAME, "body").text)
    assert flags["new_dashboard"] == (enabled == "true")
    print("PASS: Feature flags API verified")

    # Test application data API
    driver.get(BASE_URL + "/api/data")
    data = json.loads(driver.find_element(By.TAG_NAME, "body").text)
    assert data["feature_enabled"] == (enabled == "true")
    print("PASS: Application data API verified")

    print("ALL SELENIUM TESTS PASSED")

finally:
    if driver:
        driver.quit()

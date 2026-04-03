# automation.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from urllib.parse import quote_plus

def run_ai_tests(feature_type, form_fields):
    chrome_options = Options()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    wait = WebDriverWait(driver, 8)

    results = []

    try:
        feature_query = quote_plus(feature_type or "")
        driver.get(f"http://127.0.0.1:5000/sample_form?feature={feature_query}")
        driver.maximize_window()

        def clear_and_type(element_id, value):
            element = wait.until(EC.presence_of_element_located((By.ID, element_id)))
            element.clear()
            element.send_keys(value)

        valid_data = {
            "name": "Rahul Sharma",
            "email": "rahul@example.com",
            "password": "Pass@12345",
            "phone": "9876543210",
            "age": "28"
        }

        field_names = [field["name"] for field in form_fields]

        # Step 1: Trigger invalid name alert if a name field exists.
        if "name" in field_names:
            for field in form_fields:
                field_name = field["name"]
                value = "1245" if field_name == "name" else valid_data.get(field_name, "SampleValue")
                clear_and_type(field_name, value)

            submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submitBtn")))
            submit_button.click()

            invalid_alert = wait.until(EC.alert_is_present())
            alert_text = invalid_alert.text
            invalid_alert.accept()
            results.append(f"✅ Validation Alert Triggered: {alert_text}")
        else:
            results.append("⚠️ Name field not generated for this requirement, so name validation was skipped.")

        # Step 2: Fill valid data and verify success message.
        for field in form_fields:
            field_name = field["name"]
            clear_and_type(field_name, valid_data.get(field_name, "SampleValue"))

        submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submitBtn")))
        submit_button.click()

        success_banner = wait.until(EC.visibility_of_element_located((By.ID, "successMessage")))
        results.append(f"✅ Valid Submission Passed: {success_banner.text}")

    except Exception as e:
        results.append(f"⚠️ Selenium execution failed: {str(e)}")
    finally:
        driver.quit()

    return results
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

def scrape_case_details(case_type, case_number, filing_year):
    try:
        # Set up Chrome
        options = Options()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)

        # Step 1: Open eCourts
        driver.get("https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/index")
        time.sleep(3)

        # Step 2: Select State, District, Complex
        Select(driver.find_element(By.ID, "sess_state_code")).select_by_visible_text("Haryana")
        time.sleep(1)
        Select(driver.find_element(By.ID, "sess_dist_code")).select_by_visible_text("Faridabad")
        time.sleep(2)
        Select(driver.find_element(By.ID, "court_complex_code")).select_by_visible_text("District Court, Faridabad")
        time.sleep(2)

        # Step 3: Click "Case Number" tab (may change)
        driver.find_element(By.XPATH, "//a[text()='Case Number']").click()
        time.sleep(2)

        # Step 4: Fill form
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "case_type")))
        Select(driver.find_element(By.ID, "case_type")).select_by_visible_text(case_type)
        driver.find_element(By.ID, "case_no").send_keys(case_number)
        driver.find_element(By.ID, "rgyear").send_keys(filing_year)

        print("🧠 Please solve the CAPTCHA manually in the browser.")
        input("✅ Press ENTER after clicking 'Go'...")

        time.sleep(5)  # Wait for result to load

        result = {}
        try:
            result["parties"] = driver.find_element(By.ID, "petitionerRespondent").text.strip()
        except:
            result["parties"] = "N/A"

        try:
            result["filing_date"] = driver.find_element(By.ID, "fdate").text.strip()
        except:
            result["filing_date"] = "N/A"

        try:
            result["hearing_date"] = driver.find_element(By.ID, "ndate").text.strip()
        except:
            result["hearing_date"] = "N/A"

        try:
            result["pdf_link"] = driver.find_element(By.XPATH, "//a[contains(text(),'View Order')]").get_attribute("href")
        except:
            result["pdf_link"] = "No order found"

        driver.quit()

        return {
            "parsed": result,
            "raw_html": "",  # You can also add driver.page_source
            "error": None
        }

    except Exception as e:
        return {
            "parsed": None,
            "raw_html": "",
            "error": f"Scraping failed: {str(e)}"
        }

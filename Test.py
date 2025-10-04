from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.google.com")

# Handle consent popup if present
try:
    consent = driver.find_element(By.XPATH, "//button[contains(text(),'I agree')]")
    consent.click()
except:
    pass

search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium Python")
search.submit()

# Wait until results are loaded
results = WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.g"))
)

print(f"Found {len(results)} results")
for i, r in enumerate(results[:5], 1):
    title = r.find_element(By.TAG_NAME, "h3").text
    print(f"{i}: {title}")

driver.quit()

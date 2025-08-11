#the code opens a new pakwheels used car page and then opens the latest uploaded ad, copies details from the ad which include, the car name, the car model, car price, and seller comments.
#after 3 minutes the code refreshes the page and repeats the entire process again.

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def scrape_latest_ad():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        url = "https://www.pakwheels.com/used-cars/search/-/"
        driver.get(url)

        wait = WebDriverWait(driver, 15)

        # Let the page load ads properly
        time.sleep(3)

        # Wait until at least one element with the class exists
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".classified-listing-featured-listing")))

        # Find all elements with the class and click the first one
        featured_listings = driver.find_elements(By.CSS_SELECTOR, ".classified-listing-featured-listing")
        if featured_listings:
            first_element = featured_listings[0]
            first_element.click()
        else:
            print("No elements found with class 'classified-listing-featured-listing'")
            return  # Exit if no elements found

        # Wait for the ad title (usually an <h1>) to be present on the ad page
        car_name = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "h1"))).text

        # Get price
        try:
            price = driver.find_element(By.CSS_SELECTOR, ".price-box").text
        except Exception:
            price = "Price not found"

        # Get model year
        try:
            model_year = driver.find_element(
                By.XPATH, "//div[contains(text(),'Model Year')]/following-sibling::div"
            ).text
        except Exception:
            model_year = "Model Year not found"

        # Get seller comments/description
        try:
            comments = driver.find_element(By.CSS_SELECTOR, "div#description").text
        except Exception:
            comments = "No description found"

        # Print ad details
        print("\n--- Latest Car Ad Details ---")
        print(f"Car Name: {car_name}")
        print(f"Model Year: {model_year}")
        print(f"Price: {price}")
        print(f"Seller Comments:\n{comments}")
        print("------------------------------\n")

    except Exception as e:
        print("An error occurred:", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_latest_ad() 
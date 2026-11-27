# uses geko driver
# doesnt use any input function but uses a built in info to fill the form 

import sys
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import WebDriverException


url = "http://127.0.0.1:8000"
result_dir = "http://127.0.0.1:8000/result/"

HOME = Path.cwd()
DOWN_DIR = HOME / "results"


def start_driver(time: int) -> tuple[WebDriver, WebDriverWait]:
    """ returns the the driver and wait objects"""  

    options = Options()
    
    # use the custom directory
    options.set_preference("browser.download.folderList", 2)
    options.set_preference("browser.download.dir", str(DOWN_DIR))
    options.set_preference("browser.download.useDownloadDir", True)
    
    # Tell Firefox to never ask where to save specific MIME types
    options.set_preference("browser.helperApps.neverAsk.saveToDisk", 
        "application/pdf,application/zip,application/octet-stream,text/csv,image/jpeg"
    )
    
    # disable what to do with files popup
    options.set_preference("browser.helperApps.neverAsk.openFile", 
        "application/pdf,application/zip,application/octet-stream,text/csv,image/jpeg"
    )

    my_driver = webdriver.Firefox(options=options)
    return my_driver, WebDriverWait(my_driver, time)


def _scroll_and_type(driver: WebDriver, element: WebElement, text):
    # Scroll to the element first
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    element.send_keys(text)

def fill_form(driver: WebDriver, wait: WebDriverWait, **form_details) -> None:
    """ fills the form 
        might switch to actusal vars that add dict unloading overhead for 3 vars
    """
    try:
        name_bx = wait.until(EC.visibility_of_element_located((By.ID, "name")))
        age_bx = wait.until(EC.visibility_of_element_located((By.ID, "age")))
        phone_bx = wait.until(EC.visibility_of_element_located((By.ID, "phone_number")))
        id_elem = wait.until(EC.presence_of_element_located((By.ID, "id_card")))

        # send the keys
        _scroll_and_type(driver, name_bx, form_details.get("name", "johnDoe"))
        _scroll_and_type(driver, age_bx, int(form_details.get("age", "0")))
        _scroll_and_type(driver, phone_bx, form_details.get("phone_num", "*************"))

        # send the file 
        id_path = form_details.get("id_path")

        if id_path is not None:
            _scroll_and_type(driver, id_elem, str(id_path))
    except WebDriverException as err:
        print(f"Webdriver -- failed to fill form: {err}")
        driver.quit()
    except (TypeError, ValueError):
        print("Error while filling form proceeding")

        


        

def submit_form(driver: WebDriver, wait: WebDriverWait) -> None:
    """ click the submit bt"""
    submit_bt = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Submit']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_bt)
    submit_bt.click()


def read_scr_rsults(driver: WebDriver, wait: WebDriverWait) -> None:
    """ read results from the screen"""
    result_div = wait.until(EC.visibility_of_element_located((By.ID, "final-result")))

    all_results = result_div.find_elements(By.TAG_NAME, "p")

    for element in all_results:
        print(element.text)
    
def download_result(driver: WebDriver, wait: WebDriverWait) -> None:
    """ click download bt """
    dw_bt = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Download JSON']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dw_bt)
    dw_bt.click()
    


def main() -> None:
    """entry pt"""
    
    dummy_id_path = Path.cwd() / "fake_id.txt"
    dummy_id_path.write_text("This is fake ID data for automation testing.")

    dummy_form_data = {
        "name": "Automation Tester",
        "age": "25", 
        "phone_num": "+237600000000",
        "id_path": dummy_id_path
    }

    driver, wait = start_driver(10)

    try:
        driver.get(url)
        
        # 4. Pass the dictionary using ** (unpacking it into kwargs)
        fill_form(driver, wait, **dummy_form_data)
        
        submit_form(driver, wait)
        read_scr_rsults(driver, wait)
        download_result(driver, wait)
        
        print("Automation completed successfully!")
        
    except (WebDriverException, OSError) as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        input("\nPress Enter to close the browser...")
        dummy_id_path.unlink(missing_ok=True)
        driver.quit()

if __name__ == "__main__":
    main()
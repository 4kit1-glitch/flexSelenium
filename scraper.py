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


def _scroll_and_type(driver: WebDriver, element: WebElement, text: str):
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
        phone_bx = wait.until(EC.visibility_of_element_located((By.ID, "phone")))
        id_elem = wait.until(EC.presence_of_element_located((By.ID, "id_card")))

        # send the keys
    
        

        


        

def submit_form(driver: WebDriver, wait: WebDriverWait) -> None:
    submit_bt = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Submit']")))
    pass

def read_scr_rsults(driver: WebDriver) -> dict:
    pass

def download_result(driver: WebDriver) -> Path:
    pass


def main() -> None:
    pass


if __name__ == "__main__":
    pass
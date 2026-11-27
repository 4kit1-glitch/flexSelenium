# uses geko driver
# doesnt use any input function but uses a built in info to fill the form 

import sys
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import WebDriverException


url = "http://127.0.0.1:8000"
result_dir = "http://127.0.0.1:8000/result/"

HOME = Path.cwd()
DOWN_DIR = HOME / "results"


def start_driver(time: int) -> tuple[WebDriver, WebDriverWait]:
    """ returns the the driver and wait objects"""
    my_driver = webdriver.Firefox()
    return my_driver, WebDriverWait(my_driver, time)


def fill_form(driver: WebDriver, wait: WebDriverWait, **form_details) -> None:
    """ fills the form 
        might switch to actusal vars that add dict unloading overhead for 3 vars
    """

        

def submit_form(driver: WebDriver) -> None:
    pass

def read_scr_rsults(driver: WebDriver) -> dict:
    pass

def download_result(driver: WebDriver) -> Path:
    pass


def main() -> None:
    pass


if __name__ == "__main__":
    pass
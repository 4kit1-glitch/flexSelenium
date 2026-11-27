# uses geko driver

import sys
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import WebDriverException


url = "http://127.0.0.1:8000"
HOME = Path.cwd()
DOWN_DIR = HOME / "results"


def start_driver() -> tuple:
    
def submit_form() -> None:
    pass

def fill_form() -> None:
    pass

def read_scr_rsults() -> dict:
    pass

def download_result() -> Path:
    pass


def main() -> None:
    pass


if __name__ == "__main__":
    pass
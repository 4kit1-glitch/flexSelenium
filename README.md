# Django Form Selenium Automation

A Selenium automation script for testing the local Django form application in `site/`. It opens the form, enters sample data, uploads a generated test file, waits for the JavaScript-rendered results, and clicks the control that downloads a JSON report.

## Features

- Uses Selenium explicit waits to synchronize with form controls and dynamic results.
- Scrolls fields and buttons into view before interacting with them.
- Uploads a local test file through the form's file input.
- Configures Firefox download preferences and a project-local download path. Firefox currently runs with its visible browser window; headless mode is not enabled by this script.

## Prerequisites

- Python 3.9 or newer.
- Firefox installed, with a compatible `geckodriver` available on `PATH` or resolved by Selenium Manager.
- The local Django development server must be running before you start the automation. From the project directory, start it with:

  ```bash
  python site/manage.py runserver
  ```

## Installation

From the project directory, create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project's Python dependency:

```bash
python -m pip install -r requirements.txt
```

## Usage

With the Django server running at the default address, run the script from the project directory:

```bash
python scraper.py
```

The default target URL is `http://127.0.0.1:8000`. Pass a URL as the first argument to use a different server:

```bash
python scraper.py https://custom-url.com
```

After the run, the script waits for Enter before closing Firefox.

## Note on Limitations
- No enforcing check on webdriver presense

---

The main idea of this was to practice selenium on a real working site
without actually like touching any website 

if you find this helpful or if you have any questions or tips you can email me or raise an issue.

---
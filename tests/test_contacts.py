import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture(scope="function")
def driver():
    # Configure Appium Options for Android
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.udid = "48131JEBF16664"
    options.automation_name = "UiAutomator2"

    # Specify the Android Contacts app package and activity
    options.app_package = "com.google.android.contacts"
    options.app_activity = (
        "com.google.android.apps.contacts.activities.PeopleActivity"
    )

    # Connect to the local Appium server
    appium_server_url = "http://127.0.0.1:4723"
    driver = webdriver.Remote(appium_server_url, options=options)

    yield driver

    # Teardown: close session
    driver.quit()


def test_create_contact(driver):
    wait = WebDriverWait(driver, 11)

    # 1. Click Allow button (if permission dialog appears)
    try:
        allow_button = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Allow")')
            )
        )
    except TimeoutException:
        allow_button = None
    if allow_button is not None:
        allow_button.click()

    # 2. Click on "Create contact" button
    create_contact_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "Create contact")
        )
    )
    create_contact_btn.click()

    # 3. Enter First Name: "wahed"
    first_name_field = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "First name")
        )
    )
    first_name_field.send_keys("wahed")

    # 4. Enter Last Name: "MD"
    last_name_field = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "Last name")
        )
    )
    last_name_field.send_keys("MD")
    driver.hide_keyboard()

    # 5. Enter Company
    company_field = wait.until(
        EC.element_to_be_clickable(
            (
                AppiumBy.XPATH,
                "//android.widget.EditText[.//android.widget.TextView[@text='Company']]",
            )
        )
    )
    company_field.click()
    company_field.send_keys("Automation LLC")
    driver.hide_keyboard()

    # 6. Enter Phone
    phone_field = wait.until(
        EC.element_to_be_clickable(
            (
                AppiumBy.XPATH,
                "//android.widget.EditText[.//android.widget.TextView[@text='Phone (Mobile)']]",
            )
        )
    )
    phone_field.click()
    phone_field.send_keys("1234567890")
    driver.hide_keyboard()

    # 7. Enter Notes
    notes_field = wait.until(
        EC.element_to_be_clickable(
            (
                AppiumBy.XPATH,
                "//android.widget.EditText[.//android.widget.TextView[@text='Notes']]",
            )
        )
    )
    notes_field.click()
    notes_field.send_keys("first contact")
    driver.hide_keyboard()

    # 8. Save the contact
    save_button = wait.until(
        EC.element_to_be_clickable(
            (
                AppiumBy.XPATH,
                "//android.view.View[@clickable='true'][.//android.widget.TextView[@text='Save']]",
            )
        )
    )
    save_button.click()

    print("\nSuccessfully saved first contact 'wahed MD' in the Contacts app.")
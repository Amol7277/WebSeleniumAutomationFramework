import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def waitForElement(driver, timeout, element):
    WebDriverWait(driver = driver, timeout= timeout).until(EC.visibility_of_element_located(element))

def takeScreenShot(driver, name):
    allure.attach(driver.get_screenshot_as_png(),name=name,attachment_type=allure.attachment_type.PNG)


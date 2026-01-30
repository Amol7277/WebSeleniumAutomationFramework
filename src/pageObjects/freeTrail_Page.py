from selenium.webdriver.common.by import By
from src.utils.common_utils import *


class FreeTrail:

    def __init__(self,driver):
        self.driver = driver

    freeTrailLink = (By.XPATH,"//a[@data-qa='bericafeqo']")
    allowCookie = (By.ID,'onetrust-accept-btn-handler')
    closeBanner = (By.XPATH,"//button[@aria-label='close banner']")
    businessEmail = (By.ID,'page-v1-step1-email')
    agreeCheckbox = (By.NAME,'gdpr_consent_checkbox')
    createFreeTrail = (By.XPATH,"//button[@data-qa='page-su-submit']")
    error_msg_invalid_email = (By.XPATH, '//div[contains(text(),"The email address you entered is incorrect.")]')

    def test_freeTrailLink(self):
        return self.driver.find_element(*FreeTrail.freeTrailLink)

    def test_allowCookie(self):
        return self.driver.find_element(*FreeTrail.allowCookie)

    def test_closeBanner(self):
        return self.driver.find_element(*FreeTrail.closeBanner)

    def test_businessEmail(self):
        return self.driver.find_element(*FreeTrail.businessEmail)

    def test_agreeCheckbox(self):
        return self.driver.find_element(*FreeTrail.agreeCheckbox)

    def test_createFreeTrailBTN(self):
        return self.driver.find_element(*FreeTrail.createFreeTrail)

    def test_error_msg_invalid_email(self):
        return self.driver.find_element(*FreeTrail.error_msg_invalid_email)


    def clickOnFreeTrail(self):
        self.test_freeTrailLink().click()

    def allow_Cookie(self):
        waitForElement(driver=self.driver, element=self.allowCookie,timeout=10)
        self.test_allowCookie().click()

    def bannerClose(self):
        self.test_closeBanner().click()

    def enterInvaliEmail(self,email):
        self.test_businessEmail().send_keys(email)
        self.test_agreeCheckbox().click()
        self.test_createFreeTrailBTN().click()

    def verifyError(self):
        waitForElement(driver=self.driver, element=self.error_msg_invalid_email, timeout=10)
        error = self.test_error_msg_invalid_email()
        return error.text

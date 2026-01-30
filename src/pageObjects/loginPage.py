from selenium import webdriver
from selenium.webdriver.common.by import By
from src.contants.urls import Contants
from src.utils.common_utils import *



class LoginPage():

    def __init__(self, driver):
        self.driver = driver



    login = (By.ID,"login-username")
    pwd = (By.ID,"login-password")
    submit = (By.ID,"js-login-btn")
    error= (By.ID,"js-notification-box-msg")
    valid_username = (By.XPATH, '//div[@class="D(f) Ai(c) Jc(fe)"]/div/div/h6')

    # def test_openURL(self):
    #     self.driver = webdriver.Chrome()
    #     self.driver.find_element(*LoginPage.login)

    def test_getEmailID(self):
        return self.driver.find_element(*LoginPage.login)
    def test_getPwd(self):
        return self.driver.find_element(*LoginPage.pwd)
    def test_clickSignIn(self):
        return self.driver.find_element(*LoginPage.submit)

    def test_verifyError(self):
        return self.driver.find_element(*LoginPage.error)

    def test_getUserName(self):
        return self.driver.find_element(*LoginPage.valid_username)

    def test_VerifyLogin(self,uID, pwd):
        try:
            self.test_getEmailID().send_keys(uID)
            self.test_getPwd().send_keys(pwd)
            self.test_clickSignIn().click()

        except Exception as e:
            print(e)

    def verify_Error(self):
        try:
            waitForElement(driver=self.driver, element=self.error, timeout=5)
            error = self.test_verifyError().text
            return error
            # assert error.text == "Your email, password, IP address or location did not match"
        except Exception as e:
            print(e)

    def grabtheUserName(self):
        try:
            waitForElement(driver=self.driver, element=self.valid_username, timeout=10)
            userName = self.test_getUserName().text
            return userName
        except Exception as e:
            print(e)
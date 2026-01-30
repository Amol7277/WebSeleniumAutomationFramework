import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
from src.contants.urls import Contants
from src.pageObjects.loginPage import LoginPage
import os
import pytest
import allure

@pytest.fixture
def setup():
    load_dotenv()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Contants().test_vwoLoginURL())
    return driver

def test_invalidCred(setup):
    driver = setup
    login_page = LoginPage(driver)
    login_page.test_VerifyLogin(
        uID= os.getenv("INVALID_USERNAME"),
        pwd = os.getenv("INVALID_PASSWORD")
    )
    validation_error = login_page.verify_Error()
    print(validation_error)
    assert validation_error == os.getenv("ERROR_MESSAGE")


def test_validCred(setup):
    driver = setup
    login_page = LoginPage(driver)
    login_page.test_VerifyLogin(
        uID= os.getenv("VALID_USERNAME"),
        pwd = os.getenv("VALID_PASSWORD")
    )
    u_Name = login_page.grabtheUserName()
    print(u_Name)
    assert u_Name == os.getenv("ProfileName")


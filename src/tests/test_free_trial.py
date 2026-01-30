import time

import pytest
import os
import allure
from selenium import webdriver
from src.contants.urls import Contants
from src.pageObjects.freeTrail_Page import FreeTrail
from src.utils.common_utils import *
from dotenv import load_dotenv
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def setup():
    load_dotenv()
    chromeOption = Options()
    chromeOption.add_argument("--incognito")
    driver = webdriver.Chrome(chromeOption)
    driver.maximize_window()
    driver.get(Contants().test_vwoLoginURL())
    return driver

def test_FreeTrailWithInvaliEMail(setup):
    driver = setup
    freeTrail = FreeTrail(driver= driver)

    freeTrail.clickOnFreeTrail()
    freeTrail.allow_Cookie()
    freeTrail.bannerClose()
    freeTrail.enterInvaliEmail(os.getenv("INVALID_BUSINESS_EMAILID"))
    error = freeTrail.verifyError()
    print(error)
    assert error == os.getenv("INVALID_BUSINESS_EMAIL_ERROR")
    time.sleep(10)
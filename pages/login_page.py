"""
login_page.py – Page Object for the Flipkart Login Page.
URL: https://www.flipkart.com/account/login
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class LoginPage(BasePage):
    """Page Object for Flipkart Login."""

    # ── Locators ──────────────────────────────────────────────────────────────
    _EMAIL_INPUT        = (By.XPATH, "//input[@type='text' and contains(@class,'_2IX_2-')]")
    _PASSWORD_INPUT     = (By.XPATH, "//input[@type='password' and contains(@class,'_2IX_2-')]")
    _CONTINUE_BTN       = (By.XPATH, "//button[contains(@class,'_2KpZ6l') and text()='Continue']")
    _LOGIN_BTN          = (By.XPATH, "//button[contains(@class,'_2KpZ6l') and text()='Login']")
    _REQUEST_OTP_BTN    = (By.XPATH, "//button[contains(text(),'Request OTP')]")
    _ERROR_MSG          = (By.XPATH, "//div[contains(@class,'_3F5Rkw')]//span | //div[@class='_3F5Rkw']")
    _FORGOT_PWD_LINK    = (By.XPATH, "//a[contains(text(),'Forgot?')]")
    _NEW_ACCOUNT_BTN    = (By.XPATH, "//a[contains(text(),'New to Flipkart?') or contains(text(),'Create an account')]")
    _LOGIN_HEADER       = (By.XPATH, "//h1[contains(text(),'Login')] | //div[contains(@class,'_24Mop4')]//p[1]")
    _CLOSE_BTN          = (By.XPATH, "//button[contains(@class,'_2KpZ6l _2doB4z')]")
    _GOOGLE_LOGIN_BTN   = (By.XPATH, "//button[contains(@class,'_1WoBX8') and contains(text(),'Google')]")

    # ── Actions ───────────────────────────────────────────────────────────────

    def enter_email(self, email: str) -> "LoginPage":
        log.info("Entering email/phone")
        self.type_text(self._EMAIL_INPUT, email)
        return self

    def click_continue(self) -> "LoginPage":
        log.info("Clicking Continue")
        self.click(self._CONTINUE_BTN)
        self.pause(1.0)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        log.info("Entering password")
        self.type_text(self._PASSWORD_INPUT, password)
        return self

    def click_login(self) -> "HomePage":
        from pages.home_page import HomePage
        log.info("Clicking Login button")
        self.click(self._LOGIN_BTN)
        self.pause(2.0)
        return HomePage(self.driver)

    def login(self, email: str, password: str) -> "HomePage":
        """Full login flow: email → continue → password → login."""
        return (
            self.enter_email(email)
                .click_continue()
                .enter_password(password)
                .click_login()
        )

    def click_forgot_password(self) -> "LoginPage":
        log.info("Clicking Forgot Password")
        self.click(self._FORGOT_PWD_LINK)
        return self

    def click_request_otp(self) -> "LoginPage":
        log.info("Clicking Request OTP")
        self.click(self._REQUEST_OTP_BTN)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def is_login_page_displayed(self) -> bool:
        return (
            self.element_exists(self._EMAIL_INPUT)
            or "login" in self.get_current_url()
        )

    def get_error_message(self) -> str:
        try:
            return self.get_text(self._ERROR_MSG)
        except Exception:
            return ""

    def is_error_displayed(self) -> bool:
        return self.element_exists(self._ERROR_MSG)

    def is_continue_button_enabled(self) -> bool:
        try:
            el = self.find_clickable(self._CONTINUE_BTN)
            return el.is_enabled()
        except Exception:
            return False

    def is_google_login_present(self) -> bool:
        return self.element_exists(self._GOOGLE_LOGIN_BTN)

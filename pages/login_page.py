# pages/login_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    # 页面 URL
    URL = "http://demo.guru99.com/V4/"

    # 元素定位器
    USER_ID_INPUT = (By.NAME, "uid")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "tbody > tr:nth-child(1) > td > p")
    USER_ID_REMEMBER_CHECKBOX = (By.NAME, "remember")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        """加载登录页面"""
        self.driver.get(self.URL)

    def enter_user_id(self, user_id):
        """输入用户名"""
        user_id_input = self.wait.until(EC.presence_of_element_located(self.USER_ID_INPUT))
        user_id_input.clear()
        user_id_input.send_keys(user_id)

    def enter_password(self, password):
        """输入密码"""
        password_input = self.driver.find_element(*self.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)

    def click_login(self):
        """点击登录按钮"""
        login_button = self.driver.find_element(*self.LOGIN_BUTTON)
        login_button.click()

    def click_reset(self):
        """点击重置按钮"""
        reset_button = self.driver.find_element(*self.RESET_BUTTON)
        reset_button.click()

    def get_error_message(self):
        """获取错误提示信息"""
        error_element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        return error_element.text

    def is_user_id_remembered(self):
        """检查“记住用户名”复选框是否被勾选"""
        checkbox = self.driver.find_element(*self.USER_ID_REMEMBER_CHECKBOX)
        return checkbox.is_selected()

    def toggle_remember_user_id(self):
        """切换“记住用户名”复选框的状态"""
        checkbox = self.driver.find_element(*self.USER_ID_REMEMBER_CHECKBOX)
        checkbox.click()
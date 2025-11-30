# tests/test_login.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- pytest 夹具 (Fixtures) ---
@pytest.fixture(scope="module")
def driver():
    """
    初始化和关闭浏览器的夹具。
    scope="module" 表示整个测试模块只执行一次（打开和关闭一次浏览器）。
    """
    # 初始化 Chrome 浏览器
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver  # 提供驱动给测试用例
    # 测试结束后关闭浏览器
    driver.quit()

@pytest.fixture
def login_page(driver):
    """返回一个已加载的登录页面对象"""
    login_page = LoginPage(driver)
    login_page.load()
    return login_page

# --- 测试用例 ---
def test_valid_login(driver, login_page):
    # 步骤：输入凭据并登录
    login_page.enter_user_id("mngr573262")
    login_page.enter_password("yvutefu")
    login_page.click_login()

    # 断言：验证登录后的 URL 是否正确
    WebDriverWait(driver, 10).until(EC.url_to_be("http://demo.guru99.com/V4/manager/Managerhomepage.php"))
    assert "Managerhomepage" in driver.current_url

def test_invalid_username_login(login_page):
    # 步骤：输入无效用户名和有效密码
    login_page.enter_user_id("invalid_user")
    login_page.enter_password("yvutefu")
    login_page.click_login()

    # 断言：验证错误信息
    error_msg = login_page.get_error_message()
    assert "User or Password is not valid" in error_msg

def test_invalid_password_login(login_page):
    # 步骤：输入有效用户名和无效密码
    login_page.enter_user_id("mngr573262")
    login_page.enter_password("invalid_pass")
    login_page.click_login()

    # 断言：验证错误信息
    error_msg = login_page.get_error_message()
    assert "User or Password is not valid" in error_msg

# ... 你可以继续添加其他测试用例，如 TC-04, TC-05 等 ...
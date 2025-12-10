import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def browser():
    """共用瀏覽器：開啟 Chrome + 進入 login 頁面"""
    options = Options()
    options.add_argument("--lang=en-US")  # 把瀏覽器語系改成英文

    # 關掉密碼提示（比較不會被 alert 卡住）
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-save-password-bubble")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)  #  隱性等待：找元素時最多等 5 秒
    driver.get("https://the-internet.herokuapp.com/login")

    yield driver

    driver.quit()  # 測試結束後關閉瀏覽器，

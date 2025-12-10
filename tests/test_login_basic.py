from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

class TestLogin:
    """
    基本登入情境測試：
    - 帳密錯誤 → 要看到錯誤訊息
    - 帳密正確 → 要成功導到 /secure 頁面
    """
    def test_login_invalid(self, browser):
        page = LoginPage(browser)
        page.login("weong", "wrong")
        # get_error_text 會等錯誤框出現，然後回傳文字
        assert "Your username is invalid!" in page.get_error_text()

    def test_login_success(self, browser):
        """
        情境：帳號 + 密碼都正確
        目的：
        - URL 會導向 /secure
        - 代表成功登入「安全頁面」
        """
        page = LoginPage(browser)
        page.login("tomsmith", "SuperSecretPassword!")
         # 等網址真的變成含有 /secure，再做 assert
        WebDriverWait(browser, 10).until(EC.url_contains("/secure"))
        assert "/secure" in browser.current_url

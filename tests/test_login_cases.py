import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage


# 用 parametrize 把多組帳號密碼整理成一個資料表
# 多情境可以共用同一支測試流程  新增 / 調整測試案例時，只要改這個 list

@pytest.mark.parametrize(
    "username,password,should_succeed",
    [
        ("tomsmith", "SuperSecretPassword!", True),
        ("weong", "wrong", False),
        ("", "", False),
        ("tomsmith", "wrong", False),
        ("weong", "SuperSecretPassword!", False),
    ],
)
def test_login_cases(browser, username, password, should_succeed):

    """
    綜合測試：
        依照 should_succeed 判斷是要驗成功還是驗失敗
        成功：看 URL 是否進到 /secure
        失敗：看錯誤訊息裡是否包含 "invalid"
    """
    page = LoginPage(browser)
    page.login(username, password)

    if should_succeed:
           # 成功情境：等 URL 變成 /secure，再做 assert
        WebDriverWait(browser, 10).until(EC.url_contains("/secure"))
        assert "/secure" in browser.current_url
    else:
        # 失敗情境：抓錯誤訊息，統一轉小寫後檢查 "invalid"
        error_text = page.get_error_text().lower()
        assert "invalid" in error_text, f"Unexpected error message: {error_text}"

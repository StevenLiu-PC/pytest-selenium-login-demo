from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    """
    把元素定位方式集中管理「登入流程」包成方法，測試碼就會比較乾淨
    """
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    BUTTON   = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR    = (By.ID, "flash")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def login(self, username, password):
        """
        登入動作：
        - 填帳號
        - 填密碼
        - 按登入
        不在這裡做 assert只負責「操作 UI」
        """
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.BUTTON).click()

    def get_error_text(self):
        """
        取得錯誤訊息文字：
        - 等錯誤框出現 visibility_of_element_located
        - 拿到文字後去掉前後空白
        測試就可以用這個方法做各種字串判斷
        """
        error = self.wait.until(
            EC.visibility_of_element_located(self.ERROR)
        )
        return error.text.strip()
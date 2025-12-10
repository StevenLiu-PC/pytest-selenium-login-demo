# pytest + Selenium 登入測試（POM 版本）

這個專案示範如何使用：

- pytest fixture 管理瀏覽器生命週期
- Page Object Model（POM）封裝登入頁面操作
- pytest.mark.parametrize 做多組帳號密碼測試

測試目標網站：  
https://the-internet.herokuapp.com/login （公開示範站）

情境包含：

- 正確帳密登入成功
- 使用錯誤帳號、錯誤密碼、空白欄位
- 驗證網址是否導向 `/secure` 或仍停留在 `/login`
- 驗證錯誤訊息內容包含 `username` / `password` 與 `invalid`

## 執行方式

```bash
pip install -r requirements.txt
py -m pytest tests/test_login_pytest_pom.py -v

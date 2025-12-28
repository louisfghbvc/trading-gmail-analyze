📈 國泰證券自動記帳機器人 (Cathay Securities Auto Accounting)

這是一個自動化 Python 腳本，旨在解決 Google Apps Script 無法處理加密 PDF 的痛點。它能自動登入 Gmail，抓取國泰證券寄送的 加密對帳單 PDF，使用你的密碼解鎖後，解析其中的「定期定額」與「成交紀錄」表格，並自動匯入指定的 Google 試算表 (Google Sheets)。

支援 GitHub Actions，可實現完全雲端化、零成本的每日自動記帳。

✨ 功能特色
- 自動抓取：透過 IMAP 協議搜尋 Gmail 中的對帳單郵件。
- PDF 解密：利用 pdfplumber 處理受密碼保護的銀行對帳單。
- 智慧解析：自動識別 PDF 內的表格資料（支援定期定額、現股成交）。
- 雲端同步：透過 Google Sheets API 將資料寫入雲端試算表。
- 自動排程：整合 GitHub Actions，每日定時自動執行。

🛠️ 前置準備
在使用此專案前，你需要準備以下權限與金鑰：

1. Google Cloud Platform (GCP) 設定
為了讓程式能寫入 Google Sheet，你需要一個服務帳號 (Service Account)。
- 前往 Google Cloud Console。
- 建立新專案，並啟用 Google Sheets API 與 Google Drive API。
- 建立「服務帳號」，並下載 JSON 金鑰檔案。
- 重要：開啟你要記帳的 Google Sheet，點選「共用」，將服務帳號的 Email (xxx@xxx.iam.gserviceaccount.com) 加入並設為「編輯者」。

2. Gmail 應用程式密碼
為了安全登入 Gmail，不能使用原本的登入密碼。
- 前往 Google 帳戶設定 > 安全性。
- 開啟「兩步驟驗證」。
- 搜尋「應用程式密碼」，建立一組新的密碼（選擇「郵件」/「Mac」或其他裝置）。
- 記下這組 16 位數密碼。

🚀 安裝與本地執行
如果你想在自己的電腦上測試：

複製專案
git clone https://github.com/your-username/cathay-stock-accounting.git
cd cathay-stock-accounting

安裝套件
pip install -r requirements.txt

設定環境變數
建議建立一個 .env 檔案（不要上傳到 GitHub），或直接在終端機設定：
- GMAIL_USER: 你的 Gmail 信箱
- GMAIL_APP_PASSWORD: 你的 16 位數應用程式密碼
- PDF_PASSWORD: PDF 解鎖密碼 (例如 F130093742)
- GOOGLE_SHEETS_CREDENTIALS: 服務帳號 JSON 的完整內容 (字串格式)

執行
python main.py

🤖 GitHub Actions 自動化部署
若要讓程式每天在雲端自動跑，請依照以下步驟設定：

1. 將此專案 Push 到你的 GitHub Repository。
2. 進入 GitHub 專案頁面，點選 Settings > Secrets and variables > Actions。
3. 點選 New repository secret，新增以下 4 個變數：
   - Secret Name: GMAIL_USER / Value: 你的 Gmail 信箱
   - Secret Name: GMAIL_APP_PASSWORD / Value: Google 應用程式密碼
   - Secret Name: PDF_PASSWORD / Value: 身分證字號或其他 PDF 密碼
   - Secret Name: GOOGLE_SHEETS_CREDENTIALS / Value: GCP 服務帳號 JSON 的完整內容

設定完成後，GitHub Actions 會依照 .github/workflows/daily_run.yml 的設定，每天自動執行一次（預設為 UTC 10:00，約台灣時間 18:00）。

⚠️ 安全與免責聲明
- 資料隱私：本程式僅在你的本地環境或你設定的 GitHub Actions 環境中執行，不會將個資傳送給第三方。
- 敏感資訊：絕對不要將含有密碼的檔案 (如 .env 或 credentials.json) 上傳到 GitHub 公開儲存庫。請務必使用 .gitignore。
- 本工具僅供個人記帳研究使用，開發者不對資料的正確性或任何財務損失負責。

📝 授權
MIT License

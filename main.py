import os
import sys
from dotenv import load_dotenv
from gmail_client import GmailClient
from pdf_parser import PDFParser
from sheets_client import SheetsClient

# Load environment variables
load_dotenv()

GMAIL_USER = os.getenv("GMAIL_USER")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
PDF_PASSWORD = os.getenv("PDF_PASSWORD")
GOOGLE_SHEETS_CREDENTIALS = os.getenv("GOOGLE_SHEETS_CREDENTIALS")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

def main():
    if not all([GMAIL_USER, GMAIL_APP_PASSWORD, PDF_PASSWORD, GOOGLE_SHEETS_CREDENTIALS, SPREADSHEET_ID]):
        print("Error: Missing environment variables. Check your .env file or GitHub Secrets.")
        sys.exit(1)

    # 1. Initialize Clients
    gmail = GmailClient(GMAIL_USER, GMAIL_APP_PASSWORD)
    parser = PDFParser(PDF_PASSWORD)
    sheets = SheetsClient(GOOGLE_SHEETS_CREDENTIALS, SPREADSHEET_ID)

    try:
        # 2. Connect to Gmail and Search for Statements
        print("Connecting to Gmail...")
        gmail.connect()
        
        # Search for Cathay Securities statements (adjust query as needed)
        # Typical subject: "國泰證券 交易對帳單" or similar
        query = '(FROM "cathaysec.com.tw" SUBJECT "對帳單")'
        email_ids = gmail.search_emails(query)

        if not email_ids:
            print("No matching emails found.")
            return

        # Fetch the latest one
        latest_id = email_ids[-1]
        print(f"Fetching latest statement (ID: {latest_id.decode()})...")
        pdf_path = gmail.fetch_attachment(latest_id)

        if not pdf_path:
            print("No PDF attachment found in the latest email.")
            return

        print(f"Downloaded: {pdf_path}")

        # 3. Parse PDF
        print("Parsing PDF...")
        data = parser.parse_statement(pdf_path)

        # 4. Upload to Google Sheets
        if data["transactions"]:
            print(f"Found {len(data['transactions'])} transactions. Uploading...")
            sheets.append_rows("成交紀錄!A1", data["transactions"])
        
        if data["regular_investment"]:
            print(f"Found {len(data['regular_investment'])} regular investment records. Uploading...")
            sheets.append_rows("定期定額!A1", data["regular_investment"])

        print("Done!")

        # Clean up
        if os.path.exists(pdf_path):
            os.remove(pdf_path)

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        gmail.logout()

if __name__ == "__main__":
    main()

import json
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

class SheetsClient:
    def __init__(self, credentials_json, spreadsheet_id):
        self.credentials = Credentials.from_service_account_info(
            json.loads(credentials_json),
            scopes=["https://www.googleapis.com/auth/spreadsheets"]
        )
        self.service = build("sheets", "v4", credentials=self.credentials)
        self.spreadsheet_id = spreadsheet_id

    def append_rows(self, range_name, values):
        """
        Appends values to the specified range in the Google Sheet.
        """
        body = {
            "values": values
        }
        result = self.service.spreadsheets().values().append(
            spreadsheetId=self.spreadsheet_id,
            range=range_name,
            valueInputOption="USER_ENTERED",
            body=body
        ).execute()
        return result

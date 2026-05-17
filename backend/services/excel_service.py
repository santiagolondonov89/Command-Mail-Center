from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

class ExcelService:
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]

    @staticmethod
    def get_sheets_service(credentials):
        return build("sheets", "v4", credentials=credentials)

    @staticmethod
    def get_drive_service(credentials):
        return build("drive", "v3", credentials=credentials)

    @staticmethod
    def append_to_sheet(credentials, spreadsheet_id: str, range_name: str, values: list):
        try:
            service = ExcelService.get_sheets_service(credentials)

            body = {
                "values": values
            }

            result = service.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption="USER_ENTERED",
                body=body
            ).execute()

            return {"success": True, "updated_cells": result.get("updates", {}).get("updatedCells")}

        except Exception as e:
            return {"success": False, "error": str(e)}

    @staticmethod
    def get_sheet_metadata(credentials, spreadsheet_id: str):
        try:
            service = ExcelService.get_sheets_service(credentials)
            metadata = service.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()
            return {"success": True, "sheet_names": [sheet["properties"]["title"] for sheet in metadata.get("sheets", [])]}
        except Exception as e:
            return {"success": False, "error": str(e)}

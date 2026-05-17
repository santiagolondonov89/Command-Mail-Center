from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/config", tags=["config"])

class ConfigUpdate(BaseModel):
    whatsapp_number: str = None
    excel_spreadsheet_ids: list = None

config_store = {
    "whatsapp_number": None,
    "excel_spreadsheet_ids": []
}

@router.get("")
def get_config():
    return config_store

@router.post("")
def update_config(config: ConfigUpdate):
    if config.whatsapp_number:
        config_store["whatsapp_number"] = config.whatsapp_number

    if config.excel_spreadsheet_ids:
        config_store["excel_spreadsheet_ids"] = config.excel_spreadsheet_ids

    return config_store

from app.config import GOOGLE_SERVICE_ACCOUNT_JSON, INVENTORY_SHEET_ID
from app.sheets_client import read_inventory_sheet

print("GOOGLE_SERVICE_ACCOUNT_JSON:", GOOGLE_SERVICE_ACCOUNT_JSON)
print("INVENTORY_SHEET_ID:", INVENTORY_SHEET_ID)

df = read_inventory_sheet()
print(df.head())

import os
import gspread

from dotenv import load_dotenv
import pandas as pd

load_dotenv()


def extract_crm2():

    credentials_path = os.getenv(
        "GOOGLE_SERVICE_ACCOUNT_FILE"
    )

    spreadsheet_id = os.getenv(
        "GOOGLE_SHEET_ID"
    )

    worksheet_name = os.getenv(
        "GOOGLE_WORKSHEET_NAME"
    )

    # auth
    gc = gspread.service_account(
        filename=credentials_path
    )

    # Open sps
    spreadsheet = gc.open_by_key(
        spreadsheet_id
    )

    worksheet = spreadsheet.worksheet(
        worksheet_name
    )

    # Read values directly so blank or repeated sheet headers do not make
    # gspread's get_all_records() raise GSpreadException.
    values = worksheet.get_all_values()
    header_row_index = 2
    if len(values) <= header_row_index:
        df = pd.DataFrame()
    else:
        headers = []
        seen = set()
        for index, raw_header in enumerate(values[header_row_index], start=1):
            base = raw_header.strip() or f"column_{index}"
            header = base
            suffix = 2
            while header in seen:
                header = f"{base}_{suffix}"
                suffix += 1
            headers.append(header)
            seen.add(header)

        rows = [
            (row + [""] * len(headers))[:len(headers)]
            for row in values[header_row_index + 1:]
        ]
        df = pd.DataFrame(rows, columns=headers)

    print("Extraction complete")
    print("Total records:", len(df))

    return df


if __name__ == "__main__":

    df = extract_crm2()

    print(df.head())

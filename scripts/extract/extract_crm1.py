import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv


# ==========================================
# LOAD ENVIRONMENT
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


# ==========================================
# EXTRACT CRM DATABASE 1
# ==========================================

def extract_crm1():

    # Ambil konfigurasi
    file_path = Path(
        os.getenv(
            "CRM1_FILE_PATH",
            "data/landing/CRM_DATABASE_1.xlsx"
        )
    )

    sheet_name = os.getenv(
        "CRM1_SHEET_NAME",
        "CRM Database"
    )

    header_row = int(
        os.getenv("CRM1_HEADER_ROW", "5")
    )

    # Jika relative path, gunakan root project
    if not file_path.is_absolute():
        file_path = BASE_DIR / file_path

    # Validasi keberadaan file
    if not file_path.exists():
        raise FileNotFoundError(
            f"CRM Database 1 not found: {file_path}"
        )

    print("Reading CRM Database 1...")

    # Periksa worksheet
    excel_file = pd.ExcelFile(
        file_path,
        engine="openpyxl"
    )

    if sheet_name not in excel_file.sheet_names:
        raise ValueError(
            f"Worksheet '{sheet_name}' not found. "
            f"Available sheets: {excel_file.sheet_names}"
        )

    # Extract data
    df = pd.read_excel(
        excel_file,
        sheet_name=sheet_name,
        header=header_row,
        dtype=str,
        keep_default_na=False
    )

    # Standardisasi whitespace pada nama kolom saja
    df.columns = [
        str(column).strip()
        for column in df.columns
    ]

    # Validasi kolom penting
    required_columns = [
        "NAMA PENERIMA",
        "NOMOR",
        "RESI"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Hilangkan baris yang seluruh kolomnya kosong
    non_empty = df.astype(str).apply(
        lambda column: column.str.strip().ne("")
    ).any(axis=1)

    df = df.loc[non_empty].copy()

    # Informasi extraction
    print("CRM Database 1 extraction successful")
    print(f"File: {file_path.name}")
    print(f"Worksheet: {sheet_name}")
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    return df


# ==========================================
# TEST MODULE
# ==========================================

if __name__ == "__main__":

    df = extract_crm1()

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nExtraction completed.")
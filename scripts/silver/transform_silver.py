import pandas as pd

from scripts.silver.standardize import (
    clean_customer_dataframe
)

from scripts.silver.column_mapping import (
    map_crm_columns
)


def transform_silver(df, source_system):

    df = df.copy()

    # Simpan metadata Bronze
    source_row_number = df.pop(
        "_source_row_number"
    )

    ingestion_run_id = df.pop(
        "_ingestion_run_id"
    )

    row_hash = df.pop(
        "_row_hash"
    )

    # Mapping kolom sumber
    df = map_crm_columns(
        df,
        source_system
    )

    # Simpan atribut sumber yang belum masuk canonical schema
    canonical_columns = [
        "order_date",
        "order_time",
        "customer_name",
        "phone_number",
        "address",
        "province",
        "city",
        "district",
        "postal_code",
        "courier",
        "tracking_number",
        "payment_method",
        "total_price",
        "shipping_cost",
        "sku",
        "crm_operator"
    ]

    source_attributes = df.drop(
        columns=[
            col for col in canonical_columns
            if col in df.columns
        ],
        errors="ignore"
    ).to_dict(orient="records")

    # Normalisasi customer, phone, tracking
    df = clean_customer_dataframe(df)

    # Konversi tanggal
    if "order_date" in df.columns:

        df["order_date"] = pd.to_datetime(
            df["order_date"],
            errors="coerce",
            dayfirst=True
        ).dt.date

    # Konversi waktu
    if "order_time" not in df.columns:
        df["order_time"] = None

    # Konversi numerik
    for column in ["total_price", "shipping_cost"]:

        if column not in df.columns:
            df[column] = None

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Tambahkan kolom yang tidak tersedia
    all_columns = [
        "address",
        "province",
        "city",
        "district",
        "postal_code",
        "courier",
        "payment_method",
        "sku",
        "crm_operator"
    ]

    for column in all_columns:

        if column not in df.columns:
            df[column] = None

    # Metadata
    df["source_system"] = source_system

    df["source_record_id"] = None

    df["source_row_number"] = source_row_number.values

    df["ingestion_run_id"] = ingestion_run_id.values

    df["row_hash"] = row_hash.values

    df["source_attributes"] = source_attributes

    return df
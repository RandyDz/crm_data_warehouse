import json
import pandas as pd

from sqlalchemy import text


TABLE_MAPPING = {
    "CRM_1": "crm1_cleaned",
    "CRM_2": "crm2_cleaned"
}


LOAD_COLUMNS = [
    "source_system",
    "source_record_id",
    "source_row_number",
    "order_date",
    "customer_name_raw",
    "customer_name_normalized",
    "phone_number_raw",
    "phone_number_normalized",
    "phone_valid",
    "address",
    "province",
    "city",
    "district",
    "postal_code",
    "courier",
    "tracking_number_raw",
    "tracking_number_normalized",
    "payment_method",
    "total_price",
    "shipping_cost",
    "sku",
    "crm_operator",
    "source_attributes",
    "row_hash",
    "ingestion_run_id"
]


def clean_value(value):

    if value is None:
        return None

    try:
        if pd.isna(value):
            return None
    except (TypeError, ValueError):
        pass

    if hasattr(value, "isoformat"):
        return value.isoformat()

    if hasattr(value, "item"):
        return value.item()

    return value


def load_silver(df, engine, source_system):

    if source_system not in TABLE_MAPPING:
        raise ValueError("Unknown source system")

    if df.empty:
        raise ValueError(
            f"{source_system}: Silver DataFrame is empty"
        )

    table_name = TABLE_MAPPING[source_system]

    # Pastikan seluruh kolom tersedia
    for column in LOAD_COLUMNS:

        if column not in df.columns:
            df[column] = None

    df = df[LOAD_COLUMNS].copy()

    records = []

    for row in df.to_dict(orient="records"):

        record = {
            key: clean_value(value)
            for key, value in row.items()
        }

        # JSONB harus dikirim sebagai JSON
        record["source_attributes"] = json.dumps(
            record["source_attributes"] or {},
            ensure_ascii=False,
            default=str
        )

        records.append(record)

    columns_sql = ", ".join(LOAD_COLUMNS)

    values_sql = ", ".join(
        f":{column}" if column != "source_attributes"
        else "CAST(:source_attributes AS JSONB)"
        for column in LOAD_COLUMNS
    )

    insert_query = text(f"""
        INSERT INTO silver.{table_name}
        ({columns_sql})
        VALUES ({values_sql})
    """)

    delete_query = text(f"""
        DELETE FROM silver.{table_name}
        WHERE source_system = :source_system
    """)

    # Atomic transaction
    with engine.begin() as conn:

        # Hapus snapshot lama dari source yang sama
        conn.execute(
            delete_query,
            {"source_system": source_system}
        )

        # Masukkan snapshot terbaru
        conn.execute(
            insert_query,
            records
        )

    print(
        f"{source_system}: "
        f"{len(records)} records loaded into Silver"
    )
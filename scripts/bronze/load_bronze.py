import json
import hashlib
import pandas as pd

from sqlalchemy import text


# Mapping source ke tabel Bronze
TABLE_MAPPING = {
    "CRM_1": "crm1_raw",
    "CRM_2": "crm2_raw"
}


def clean_json_value(value):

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


def generate_row_hash(row):

    payload = json.dumps(
        row,
        sort_keys=True,
        ensure_ascii=False,
        default=str
    )

    return hashlib.sha256(
        payload.encode("utf-8")
    ).hexdigest()


def load_bronze(
    df,
    engine,
    source_system,
    ingestion_run_id
):

    if source_system not in TABLE_MAPPING:
        raise ValueError("Unknown source system")

    if df.empty:
        raise ValueError(
            f"{source_system} returned empty dataframe"
        )

    table_name = TABLE_MAPPING[source_system]

    records = []

    for row_number, row in enumerate(
        df.to_dict(orient="records"),
        start=1
    ):

        raw_data = {
            str(key): clean_json_value(value)
            for key, value in row.items()
        }

        records.append({

            "ingestion_run_id": ingestion_run_id,

            "source_row_number": row_number,

            "raw_data": json.dumps(
                raw_data,
                ensure_ascii=False
            ),

            "row_hash": generate_row_hash(raw_data)

        })

    insert_query = text(f"""
        INSERT INTO bronze.{table_name}
        (
            ingestion_run_id,
            source_row_number,
            raw_data,
            row_hash
        )
        VALUES
        (
            :ingestion_run_id,
            :source_row_number,
            CAST(:raw_data AS JSONB),
            :row_hash
        )
    """)

    log_query = text("""
        INSERT INTO bronze.ingestion_log
        (
            ingestion_run_id,
            source_system,
            started_at,
            finished_at,
            source_record_count,
            status
        )
        VALUES
        (
            :ingestion_run_id,
            :source_system,
            NOW(),
            NOW(),
            :total_records,
            'SUCCESS'
        )
    """)

    # Transaction database
    with engine.begin() as conn:

        conn.execute(
            insert_query,
            records
        )

        conn.execute(
            log_query,
            {
                "ingestion_run_id": ingestion_run_id,
                "source_system": source_system,
                "total_records": len(records)
            }
        )

    print(
        f"{source_system}: "
        f"{len(records)} records inserted successfully"
    )
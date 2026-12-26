import pandas as pd

from sqlalchemy import text


TABLE_MAPPING = {
    "CRM_1": "crm1_raw",
    "CRM_2": "crm2_raw"
}


def extract_bronze(engine, source_system):

    if source_system not in TABLE_MAPPING:
        raise ValueError("Unknown source system")

    table_name = TABLE_MAPPING[source_system]

    query = text(f"""
        SELECT
            ingestion_run_id,
            source_row_number,
            raw_data,
            row_hash

        FROM bronze.{table_name}

        WHERE ingestion_run_id = (

            SELECT ingestion_run_id

            FROM bronze.ingestion_log

            WHERE source_system = :source_system
              AND status = 'SUCCESS'

            ORDER BY finished_at DESC

            LIMIT 1
        )

        ORDER BY source_row_number
    """)

    with engine.connect() as conn:

        result = conn.execute(
            query,
            {"source_system": source_system}
        )

        rows = result.mappings().all()

    if not rows:
        raise ValueError(
            f"No successful Bronze ingestion found: {source_system}"
        )

    records = []

    for row in rows:

        record = dict(row["raw_data"])

        record["_source_row_number"] = row["source_row_number"]

        record["_ingestion_run_id"] = str(
            row["ingestion_run_id"]
        )

        record["_row_hash"] = row["row_hash"]

        records.append(record)

    df = pd.DataFrame(records)

    print(
        f"{source_system}: "
        f"{len(df)} records extracted from Bronze"
    )

    return df
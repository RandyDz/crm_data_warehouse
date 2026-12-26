from config.database import get_engine

from scripts.silver.extract_bronze import (
    extract_bronze
)

from scripts.silver.transform_silver import (
    transform_silver
)

from scripts.silver.load_silver import (
    load_silver
)


def process_source(engine, source_system):

    print(f"\nProcessing {source_system}")

    # 1. Extract
    df = extract_bronze(
        engine,
        source_system
    )

    # 2. Transform
    df_clean = transform_silver(
        df,
        source_system
    )

    # 3. Load
    load_silver(
        df_clean,
        engine,
        source_system
    )

    print(
        f"{source_system} Silver processing completed"
    )

    return len(df_clean)


def main():

    engine = get_engine()

    # CRM 1
    total_crm1 = process_source(
        engine,
        "CRM_1"
    )

    # CRM 2
    total_crm2 = process_source(
        engine,
        "CRM_2"
    )

    print("\n========== SILVER SUMMARY ==========")

    print("CRM 1:", total_crm1)

    print("CRM 2:", total_crm2)

    print("Total:", total_crm1 + total_crm2)


if __name__ == "__main__":

    main()
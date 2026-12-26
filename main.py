import uuid

from config.database import get_engine

from scripts.extract.extract_crm1 import extract_crm1
from scripts.extract.extract_crm2 import extract_crm2

from scripts.bronze.load_bronze import load_bronze


def main():

    engine = get_engine()

    # ==================================
    # 1. EXTRACT
    # ==================================

    print("Extracting CRM 1...")

    crm1 = extract_crm1()

    print("CRM 1 records:", len(crm1))


    print("Extracting CRM 2...")

    crm2 = extract_crm2()

    print("CRM 2 records:", len(crm2))


    # Validasi extraction
    if crm1.empty:
        raise ValueError("CRM 1 extraction returned empty data")

    if crm2.empty:
        raise ValueError("CRM 2 extraction returned empty data")


    # ==================================
    # 2. LOAD BRONZE
    # ==================================

    print("Loading CRM 1 to Bronze...")

    load_bronze(
        df=crm1,
        engine=engine,
        source_system="CRM_1",
        ingestion_run_id=str(uuid.uuid4())
    )


    print("Loading CRM 2 to Bronze...")

    load_bronze(
        df=crm2,
        engine=engine,
        source_system="CRM_2",
        ingestion_run_id=str(uuid.uuid4())
    )


    print("Bronze ingestion completed!")


if __name__ == "__main__":

    main()
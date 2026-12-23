# crm_data_warehouse
crm_data_warehouse/
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── credentials/
│   └── service_account.json
│
├── data/
│   ├── landing/
│   └── archive/
│
├── logs/
│
├── scripts/
│   ├── extract/
│   │   ├── extract_crm1.py
│   │   └── extract_crm2.py
│   │
│   ├── bronze/
│   │   └── load_bronze.py
│   │
│   ├── silver/
│   │   ├── standardize.py
│   │   ├── validate.py
│   │   └── build_unified.py
│   │
│   ├── matching/
│   │   ├── generate_candidates.py
│   │   └── apply_decisions.py
│   │
│   └── gold/
│       └── build_gold.py
│
├── sql/
│   ├── 01_create_schemas.sql
│   ├── 02_create_bronze.sql
│   ├── 03_create_silver.sql
│   ├── 04_create_gold.sql
│   └── 05_data_quality.sql
│
├── .env
├── .gitignore
├── requirements.txt
└── main.py

-- Silver layer tables for cleaned CRM data

-- crm 1
CREATE TABLE IF NOT EXISTS silver.crm1_cleaned (

    silver_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    source_system VARCHAR(50) NOT NULL,

    source_record_id TEXT,

    source_row_number BIGINT,

    order_date DATE,

    customer_name_raw TEXT,

    customer_name_normalized TEXT,

    phone_number_raw TEXT,

    phone_number_normalized TEXT,

    phone_valid BOOLEAN,

    address TEXT,

    province TEXT,

    city TEXT,

    district TEXT,

    postal_code TEXT,

    courier TEXT,

    tracking_number_raw TEXT,

    tracking_number_normalized TEXT,

    payment_method TEXT,

    total_price NUMERIC(18, 2),

    shipping_cost NUMERIC(18, 2),

    sku TEXT,

    crm_operator TEXT,

    source_attributes JSONB,

    row_hash TEXT NOT NULL,

    ingestion_run_id UUID NOT NULL,

    cleaned_at TIMESTAMPTZ DEFAULT NOW()

);

-- crm 2
CREATE TABLE IF NOT EXISTS silver.crm2_cleaned (

    silver_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    source_system VARCHAR(50) NOT NULL,

    source_record_id TEXT,

    source_row_number BIGINT,

    order_date DATE,

    customer_name_raw TEXT,

    customer_name_normalized TEXT,

    phone_number_raw TEXT,

    phone_number_normalized TEXT,

    phone_valid BOOLEAN,

    address TEXT,

    province TEXT,

    city TEXT,

    district TEXT,

    postal_code TEXT,

    courier TEXT,

    tracking_number_raw TEXT,

    tracking_number_normalized TEXT,

    payment_method TEXT,

    total_price NUMERIC(18, 2),

    shipping_cost NUMERIC(18, 2),

    sku TEXT,

    crm_operator TEXT,

    source_attributes JSONB,

    row_hash TEXT NOT NULL,

    ingestion_run_id UUID NOT NULL,

    cleaned_at TIMESTAMPTZ DEFAULT NOW()

);

CREATE INDEX IF NOT EXISTS idx_silver_crm1_ingestion
ON silver.crm1_cleaned(ingestion_run_id);

CREATE INDEX IF NOT EXISTS idx_silver_crm1_phone
ON silver.crm1_cleaned(phone_number_normalized);

CREATE INDEX IF NOT EXISTS idx_silver_crm1_tracking
ON silver.crm1_cleaned(tracking_number_normalized);

CREATE INDEX IF NOT EXISTS idx_silver_crm2_ingestion
ON silver.crm2_cleaned(ingestion_run_id);

CREATE INDEX IF NOT EXISTS idx_silver_crm2_phone
ON silver.crm2_cleaned(phone_number_normalized);

CREATE INDEX IF NOT EXISTS idx_silver_crm2_tracking
ON silver.crm2_cleaned(tracking_number_normalized);

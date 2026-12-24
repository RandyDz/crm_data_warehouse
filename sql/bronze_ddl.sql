-- Moniotring table when pipeline is executed
CREATE TABLE bronze.ingestion_log (

    ingestion_run_id UUID PRIMARY KEY,

    source_system VARCHAR(50) NOT NULL,

    started_at TIMESTAMPTZ DEFAULT NOW(),

    finished_at TIMESTAMPTZ,

    source_record_count BIGINT,

    status VARCHAR(30),

    error_message TEXT

);

-- crm 1
CREATE TABLE bronze.crm1_raw (

    bronze_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    ingestion_run_id UUID NOT NULL,

    source_record_id TEXT,

    source_row_number BIGINT,

    raw_data JSONB NOT NULL,

    row_hash TEXT NOT NULL,

    ingested_at TIMESTAMPTZ DEFAULT NOW()

);

-- crm 2
CREATE TABLE bronze.crm2_raw (

    bronze_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    ingestion_run_id UUID NOT NULL,

    source_record_id TEXT,

    source_row_number BIGINT,

    raw_data JSONB NOT NULL,

    row_hash TEXT NOT NULL,

    ingested_at TIMESTAMPTZ DEFAULT NOW()

);

CREATE INDEX idx_crm1_ingestion
ON bronze.crm1_raw(ingestion_run_id);

CREATE INDEX idx_crm2_ingestion
ON bronze.crm2_raw(ingestion_run_id);
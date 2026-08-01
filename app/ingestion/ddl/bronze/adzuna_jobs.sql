CREATE TABLE IF NOT EXISTS {{catalog}}.{{schema}}.adzuna_jobs (
    id STRING COMMENT 'Unique job identifier in Adzuna',
    title STRING COMMENT 'Job title as published by the company',
    description STRING COMMENT 'Job description; may come truncated from the API',
    created TIMESTAMP COMMENT 'Original publish timestamp of the job on Adzuna',
    redirect_url STRING COMMENT 'Public URL to access the job listing',
    adref STRING COMMENT 'Adzuna reference token used for click tracking',
    latitude DOUBLE COMMENT 'Approximate latitude of the job location',
    longitude DOUBLE COMMENT 'Approximate longitude of the job location',
    salary_min DOUBLE COMMENT 'Minimum salary reported; null when not disclosed',
    salary_max DOUBLE COMMENT 'Maximum salary reported; null when not disclosed',
    salary_is_predicted STRING COMMENT 'Indicates whether salary was estimated ("1") or provided by the company ("0")',
    contract_type STRING COMMENT 'Contract type (e.g. contract, permanent); null when not informed',
    company STRUCT<display_name: STRING> COMMENT 'Hiring company data, kept nested as returned by the source',
    location STRUCT<
        display_name: STRING,
        area: ARRAY<STRING>
    > COMMENT 'Job location, from country down to city, kept nested as returned by the source',
    category STRUCT<
        tag: STRING,
        label: STRING
    > COMMENT 'Job category per Adzuna classification; frequently "unknown"',
    country STRING COMMENT 'Country code of the search that produced this record (e.g. br, de, gb)',
    search_term STRING COMMENT 'Search term used in the API call that returned this job',
    ingested_at TIMESTAMP COMMENT 'Timestamp when this record was ingested into Bronze'
)
USING DELTA
COMMENT 'Raw job postings ingested from Adzuna API';
CREATE OR REPLACE TABLE clean_market_data AS

SELECT
    TRIM(Commodity) AS commodity,
    TRIM("Commodity Group") AS commodity_group,
    DATE '2026-12-19' AS report_date,
    TRY_CAST(REPLACE(CAST("Price on 19 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS market_price,
    TRY_CAST(REPLACE(CAST("Arrival on 19 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS arrival,
    TRY_CAST(REPLACE(CAST("MSP (Rs./Quintal) 2026-27" AS VARCHAR), ',', '') AS DOUBLE)
        AS msp
FROM read_csv_auto(
    'C:/Users/ADMIN/Downloads/Market_Wise_Price_Arrival_23-12-2026_11-23-21_PM_cleaned.csv',
    header = TRUE
)
WHERE Commodity IS NOT NULL
  AND "Commodity Group" IS NOT NULL

UNION ALL

SELECT
    TRIM(Commodity) AS commodity,
    TRIM("Commodity Group") AS commodity_group,
    DATE '2026-12-20' AS report_date,
    TRY_CAST(REPLACE(CAST("Price on 20 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS market_price,
    TRY_CAST(REPLACE(CAST("Arrival on 20 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS arrival,
    TRY_CAST(REPLACE(CAST("MSP (Rs./Quintal) 2026-27" AS VARCHAR), ',', '') AS DOUBLE)
        AS msp
FROM read_csv_auto(
    'C:/Users/ADMIN/Downloads/Market_Wise_Price_Arrival_23-12-2026_11-23-21_PM_cleaned.csv',
    header = TRUE
)
WHERE Commodity IS NOT NULL
  AND "Commodity Group" IS NOT NULL

UNION ALL

SELECT
    TRIM(Commodity) AS commodity,
    TRIM("Commodity Group") AS commodity_group,
    DATE '2026-12-21' AS report_date,
    TRY_CAST(REPLACE(CAST("Price on 21 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS market_price,
    TRY_CAST(REPLACE(CAST("Arrival on 21 Dec, 2026" AS VARCHAR), ',', '') AS DOUBLE)
        AS arrival,
    TRY_CAST(REPLACE(CAST("MSP (Rs./Quintal) 2026-27" AS VARCHAR), ',', '') AS DOUBLE)
        AS msp
FROM read_csv_auto(
    'C:/Users/ADMIN/Downloads/Market_Wise_Price_Arrival_23-12-2026_11-23-21_PM_cleaned.csv',
    header = TRUE
)
WHERE Commodity IS NOT NULL
  AND "Commodity Group" IS NOT NULL;

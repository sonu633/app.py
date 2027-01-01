CREATE OR REPLACE VIEW market_business_measures AS

SELECT
    commodity,
    commodity_group,
    report_date,
    market_price,
    arrival,
    msp,

    -- Market Price vs MSP
    (market_price - msp) AS msp_margin,

    -- MSP Margin Percentage
    CASE
        WHEN msp > 0
        THEN ((market_price - msp) / msp) * 100
        ELSE NULL
    END AS msp_margin_percentage

FROM clean_market_data;
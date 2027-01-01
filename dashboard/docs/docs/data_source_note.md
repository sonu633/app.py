# Data Source Note – HarvestIQ

**Project:** HarvestIQ – Phase 1: Data Foundation and Market Analytics

**Document Version:** 1.0

**Prepared By:** Data Analytics Team

**Purpose:** Documentation of public market data sources, download dates, data coverage, and missing market days.

## 1. Data Source Information

| Field | Details |
|---|---|
| Dataset Name | Market-Wise Price & Arrival Report |
| Data Provider | Government of India – Agmarknet |
| Data Type | Agricultural Market Price and Arrival Data |
| Data Format | CSV |
| Download Date | [Enter actual download date] |
| Data Coverage | [Enter actual start and end dates] |
| Original File | Market_Wise_Price_Arrival.csv |
| Storage Location | data/raw/ |

**Official Data Source:** https://agmarknet.gov.in/

## 2. Data Collection Method

The agricultural market dataset was collected from the publicly available Agmarknet portal.

The original downloaded file was retained in its raw format to maintain data integrity and traceability.

No manual modifications, deletions, or corrections were made to the original public dataset.

## 3. Data Coverage

The dataset contains information about:

- Commodity names
- Market names
- Commodity groups
- Minimum prices
- Maximum prices
- Modal prices
- Market arrivals
- Reporting dates

**Coverage Period:** [Enter actual date range]

## 4. Missing Market Days

Missing market days were identified by checking the available reporting dates against the expected date range.

| Date | Market | Status | Remarks |
|---|---|---|---|
| [Date] | [Market name] | Not Available | No record found |
| [Date] | [Market name] | Not Available | Reporting data unavailable |
| [Date] | [Market name] | Available | Record found |

Note: The table should contain only verified missing dates. Do not assume that a missing record means the market was closed.

## 5. Data Integrity and Handling Policy

The following rules were followed:

1. Original public data was preserved without manual editing.
2. Raw data was stored separately from processed data.
3. Data cleaning was performed using Python and SQL.
4. Missing values were identified and documented.
5. Duplicate records were detected during validation.
6. All transformations were performed programmatically.
7. Processed datasets were stored separately for analysis.

## 6. File Management

- `data/raw/` – Original downloaded public dataset.
- `data/processed/` – Cleaned and validated dataset.
- `docs/` – Data source and documentation files.

## 7. Conclusion

The data collection process maintains transparency, reproducibility, and data integrity. The original public dataset remains unchanged, while all cleaning and transformation activities are performed through documented and repeatable processes.

**Prepared for:** HarvestIQ Phase 1 – Data Foundation and Market Analytics
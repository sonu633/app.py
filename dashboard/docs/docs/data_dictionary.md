# HarvestIQ – Data Dictionary

**Project:** HarvestIQ  
**Version:** 1.0.0  
**Phase:** Data Foundation and Market Analytics

## 1. Introduction

This document defines the important fields used in HarvestIQ datasets.

It describes the field names, data types, definitions, and purposes.

The definitions below represent the expected logical schema. Actual source column names must be mapped and verified against the supplied files.

## 2. Client Transaction Dataset

| Column Name | Data Type | Description |
|---|---|---|
| transaction_id | String | Unique transaction identifier |
| transaction_date | Date | Date of transaction |
| commodity | String | Name of agricultural commodity |
| variety | String | Commodity variety |
| state | String | State name |
| district | String | District name |
| market | String | Transaction market |
| quantity | Float | Quantity traded |
| purchase_price | Float | Purchase price per unit |
| selling_price | Float | Selling price per unit |
| total_value | Float | Total transaction value |

## 3. Market Price Dataset

| Column Name | Data Type | Description |
|---|---|---|
| arrival_date | Date | Date of market arrival |
| state | String | State name |
| district | String | District name |
| market | String | Market name |
| commodity | String | Commodity name |
| variety | String | Commodity variety |
| min_price | Float | Minimum market price |
| max_price | Float | Maximum market price |
| modal_price | Float | Most frequently reported market price |
| arrival_quantity | Float | Quantity arriving in the market |

## 4. MSP Reference Dataset

| Column Name | Data Type | Description |
|---|---|---|
| commodity | String | Crop name |
| season | String | Agricultural season |
| financial_year | String | Applicable financial year |
| msp_price | Float | Minimum Support Price |
| unit | String | Measurement unit |
| effective_date | Date | Applicable date, if available |

## 5. Important Calculated Fields

### Price Gap

Formula:

Client Selling Price - Market Modal Price

### MSP Margin

Formula:

Market Modal Price - MSP Price

### Total Transaction Value

Formula:

Quantity × Selling Price

### Price Gap Percentage

Formula:

((Client Selling Price - Market Modal Price) / Market Modal Price) × 100

## 6. Data Type Standards

- String: Text-based information.
- Integer: Whole numbers.
- Float: Decimal numerical values.
- Date: Standardized date values.
- Boolean: True / False values.

## 7. Data Dictionary Maintenance

The data dictionary should be updated whenever:
- New columns are added.
- Existing column definitions change.
- New datasets are introduced.
- Calculated KPIs are modified.

## 8. Conclusion

This data dictionary provides a common understanding of the datasets and supports consistent data processing, validation, and analysis.
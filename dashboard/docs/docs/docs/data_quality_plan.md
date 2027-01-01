# HarvestIQ – Data Quality Plan

**Project:** HarvestIQ  
**Phase:** Phase 1  
**Version:** 1.0.0

## 1. Introduction

The purpose of this document is to define the data quality standards and validation procedures used in HarvestIQ.

Data quality checks help ensure that the analytical results are accurate, consistent, and reliable.

## 2. Data Quality Objectives

1. Identify missing values.
2. Detect duplicate records.
3. Validate data types.
4. Identify invalid prices.
5. Standardize commodity names.
6. Validate transaction dates.
7. Maintain data consistency.

## 3. Data Quality Dimensions

| Dimension | Description |
|---|---|
| Completeness | Required information should be available |
| Accuracy | Values should be valid and correct |
| Consistency | Data should follow common standards |
| Uniqueness | Duplicate records should be identified |
| Validity | Values should follow defined rules |
| Timeliness | Data should represent the correct period |

## 4. Data Validation Rules

### Rule 1: Missing Values
Identify missing values in important columns.

### Rule 2: Duplicate Records
Identify duplicate transaction records using appropriate business keys.

### Rule 3: Data Types
Validate date, numerical, and text columns.

### Rule 4: Price Validation
Price values should be numeric and non-negative.

### Rule 5: Quantity Validation
Quantity values should be numeric and non-negative.

### Rule 6: Date Validation
Transaction dates should follow the expected date format and reporting period.

### Rule 7: Commodity Validation
Standardize commodity names before performing comparisons.

## 5. Data Quality Metrics

| Metric | Calculation |
|---|---|
| Total Records | Total number of rows |
| Missing Records | Rows with missing required values |
| Duplicate Records | Duplicate rows identified |
| Valid Records | Records passing validation |
| Invalid Records | Records failing validation |
| Completeness % | Complete required fields / Total required fields × 100 |
| Validity % | Valid records / Total records × 100 |

## 6. Data Cleaning Process

1. Load raw data.
2. Inspect columns and data types.
3. Identify missing values.
4. Detect duplicates.
5. Standardize column names.
6. Convert data types.
7. Validate business rules.
8. Save cleaned data.
9. Generate quality reports.

## 7. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing |
| Pandas | Data cleaning |
| DuckDB | Analytical queries |
| Pandera | Schema validation |
| Streamlit | Quality dashboard |
| GitHub Actions | Automated testing |

## 8. Data Quality Reporting

The quality report should contain:

- Total rows processed.
- Accepted records.
- Rejected records.
- Duplicate records.
- Missing values.
- Validation status.
- File-wise processing results.

Each of the 12 monthly files should have an individual processing log.

## 9. Error Handling

- Preserve original source files.
- Record validation errors.
- Avoid silently deleting invalid records.
- Document any cleaning decisions.
- Review critical issues before using the data.

## 10. Acceptance Criteria

The dataset can be considered ready for analysis when:

- Required columns are available.
- Data types are standardized.
- Critical validation checks pass.
- Duplicate records are reviewed.
- Missing values are documented.
- Processing results are recorded.

## 11. Conclusion

This plan establishes a consistent approach to maintaining data quality throughout the HarvestIQ data-processing pipeline.
# HarvestIQ – Client Requirements Document

**Project:** HarvestIQ  
**Organization:** LogicVeda Technologies  
**Phase:** Phase 1 – Data Foundation and Market Analytics  
**Version:** 1.0.0  
**Status:** Draft – Pending Client Confirmation

## 1. Project Background

HarvestIQ is designed to provide agricultural businesses with insights into their historical transactions and external market performance.

The platform will compare client transaction prices with agricultural market prices and applicable Minimum Support Prices (MSP).

## 2. Business Objectives

The client expects the platform to:

1. Analyze historical transaction data.
2. Compare client prices with market prices.
3. Identify commodity-wise price differences.
4. Analyze market trends.
5. Compare market prices with MSP.
6. Provide interactive dashboards.
7. Generate meaningful business insights.

## 3. Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Data Import | Import 12 monthly transaction files |
| FR-02 | Data Cleaning | Handle missing and duplicate records |
| FR-03 | Data Validation | Validate schema and business rules |
| FR-04 | Data Storage | Store cleaned data in Parquet |
| FR-05 | Market Analysis | Analyze agricultural market prices |
| FR-06 | Price Comparison | Compare client and market prices |
| FR-07 | MSP Analysis | Compare market prices with MSP |
| FR-08 | Dashboard | Develop interactive Streamlit dashboard |
| FR-09 | Reporting | Display analytical findings |
| FR-10 | Deployment | Package application using Docker |

## 4. Non-Functional Requirements

### Performance
The application should process the available datasets efficiently.

### Reliability
The system should handle data validation errors and provide meaningful error messages.

### Maintainability
The project should follow a modular folder structure.

### Security
Confidential client information should be protected.

### Usability
The dashboard should be easy to understand and navigate.

## 5. Technology Requirements

| Technology | Purpose |
|---|---|
| Python 3.11+ | Main programming language |
| Pandas | Data cleaning |
| DuckDB | Data querying |
| Parquet | Processed data storage |
| Pandera | Data validation |
| Prefect | Workflow orchestration |
| Streamlit | Dashboard development |
| Docker | Containerization |
| GitHub Actions | CI/CD automation |

## 6. Expected Dashboard Sections

1. Business Overview
2. Transaction Analysis
3. Commodity Analysis
4. Market Price Analysis
5. Client–Market Price Gap Analysis
6. Market Price–MSP Margin Analysis
7. Data Quality Summary

## 7. Expected Deliverables

- Source code.
- Processed datasets.
- Data dictionary.
- Data quality documentation.
- Market analytics report.
- Streamlit dashboard.
- Docker configuration.
- GitHub Actions workflow.
- Technical design documentation.
- Project demonstration video.

## 8. Assumptions and Dependencies

- Client provides the required historical transaction files.
- Market data is available from an appropriate public source.
- MSP reference data is available for relevant commodities and seasons.
- Required data fields can be mapped between client and market datasets.
- Client reviews the proposed design and provides feedback.

## 9. Out of Scope

Unless separately approved, the following are not included in Phase 1:

- Real-time commodity price prediction.
- Automated trading.
- Financial transaction processing.
- Production-grade forecasting services.
- Direct integration with external client ERP systems.

## 10. Acceptance Criteria

The project will be ready for review when:

- All 12 monthly files have processing logs.
- Data cleaning and validation are implemented.
- Analytical calculations are documented.
- Dashboard sections are functional.
- Required documentation is available.
- Application execution is tested.

Final acceptance will depend on client review and confirmation.

## 11. Client Review

**Prepared By:** HarvestIQ Development Team

**Reviewed By:** [Client Representative]

**Review Date:** [DD-MM-YYYY]

**Approval Status:** Pending Client Confirmation
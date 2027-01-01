# HarvestIQ – Technical Design Document

**Project:** HarvestIQ  
**Organization:** LogicVeda Technologies  
**Phase:** Phase 1 – Data Foundation and Market Analytics  
**Version:** 1.0.0  
**Document Status:** Draft – Pending Client Approval  
**Technology:** Python, Pandas, DuckDB, Parquet, Streamlit, Docker

---

## 1. Project Overview

HarvestIQ is a data-driven analytics platform designed to help agricultural businesses understand their historical transactions and compare their prices with actual market prices.

The platform supports:
- Farmer Producer Companies (FPCs)
- Cold Storage Businesses
- Agricultural Aggregators
- Ginning Factories
- Traders and Commission Agents
- Cooperatives and Growers' Societies

## 2. Project Objectives

1. Collect and organize historical client transaction data.
2. Clean and validate raw agricultural datasets.
3. Identify missing values and duplicate records.
4. Compare client selling prices with market prices.
5. Analyze commodity-wise price differences.
6. Calculate market price and MSP margins.
7. Develop an interactive Streamlit dashboard.
8. Generate meaningful business insights.

## 3. System Architecture

The proposed system follows a structured data-processing pipeline.

Raw Data → Data Cleaning → Data Validation → Data Processing → Analytics → Dashboard

### Architecture Components

| Component | Technology | Purpose |
|---|---|---|
| Data Collection | CSV / Excel | Import source data |
| Data Cleaning | Pandas | Handle missing and duplicate records |
| Data Storage | Parquet | Store processed datasets |
| Query Engine | DuckDB | Efficient analytical queries |
| Validation | Pandera | Validate data structure and rules |
| Orchestration | Prefect | Manage workflow execution |
| Visualization | Streamlit | Interactive dashboard |
| Containerization | Docker | Consistent application environment |
| CI/CD | GitHub Actions | Automated testing |

## 4. Data Processing Workflow

### Step 1: Data Collection
- Collect 12 monthly client transaction files.
- Collect public agricultural market-price data.
- Store original files in the raw data directory.

### Step 2: Data Cleaning
- Remove duplicate records where appropriate.
- Identify missing values.
- Standardize column names.
- Convert date and numeric columns.
- Handle invalid records.

### Step 3: Data Validation
- Validate required columns.
- Check data types.
- Verify price and quantity values.
- Check date formats.
- Generate validation reports.

### Step 4: Data Storage
- Store cleaned data in Parquet format.
- Use DuckDB for analytical queries.

### Step 5: Data Analysis
- Commodity-wise price analysis.
- Market-wise price comparison.
- Monthly transaction analysis.
- Client–Market Price Gap Analysis.
- Market Price–MSP Margin Analysis.

### Step 6: Dashboard Development
Develop interactive dashboard sections for:
- Business Overview
- Commodity Analysis
- Market Price Analysis
- MSP Analysis
- Data Quality Summary

## 5. Dashboard Design

The dashboard will display:

**KPIs**
- Total Transactions
- Total Commodities
- Average Market Price
- Average Client Selling Price
- Total Arrivals
- Average Price Gap

**Visualizations**
- Monthly price trends
- Commodity-wise price comparison
- Market-wise price analysis
- MSP versus market price
- Transaction distribution

## 6. Project Folder Structure

```text
HarvestIQ/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── design_document.md
│   ├── data_source_note.md
│   ├── data_dictionary.md
│   ├── data_quality_plan.md
│   ├── client_requirements.md
│   └── approval_status.md
│
├── sql/
├── dashboard/
├── .github/workflows/
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
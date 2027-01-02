# 🌾 HarvestIQ – Agricultural Data Foundation & Market Analytics

### Turning Agricultural Data into Business Insights

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?logo=pandas)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-yellow)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)
![Version](https://img.shields.io/badge/Version-1.0.0-green)
![Project](https://img.shields.io/badge/Project-HarvestIQ-success)

---

## 📌 Project Overview

HarvestIQ is an agricultural data analytics project designed to establish a reliable data foundation and generate meaningful market insights.

The project combines historical client transaction data with publicly available agricultural market information to analyse market prices, commodity trends, business performance and potential price differences.

**Primary Objective:** Transform raw agricultural data into structured, validated and actionable business insights.

## 📑 Quick Navigation

- [Project Objectives](#-project-objectives)
- [Project Architecture](#-project-architecture)
- [Technology Stack](#-technology-stack)
- [Project Features](#-key-features)
- [Data Sources](#-data-sources)
- [Project Structure](#-project-structure)
- [Installation](#-installation-and-setup)
- [Run Dashboard](#-run-the-dashboard)
- [Analysis and KPIs](#-analysis-and-kpis)
- [Documentation](#-project-documentation)
- [Team](#-project-team)
- [Future Scope](#-future-scope)

## 🎯 Project Objectives

1. Establish a structured agricultural data foundation.
2. Process and validate 12 months of client transaction data.
3. Analyse public agricultural market prices and arrivals.
4. Compare client transaction prices with market prices.
5. Analyse commodity-wise and monthly business performance.
6. Develop an interactive Streamlit analytics dashboard.
7. Document data quality, sources and business findings.

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[Client Transaction Data] --> C[Data Ingestion]
    B[Public Market Data] --> C
    C --> D[Data Cleaning]
    D --> E[Data Validation]
    E --> F[DuckDB and Parquet]
    F --> G[SQL Analytics]
    G --> H[Streamlit Dashboard]
    G --> I[Findings Report]
    E --> J[Data Quality Note]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Data processing |
| Pandas | Data cleaning and analysis |
| DuckDB | Analytical SQL queries |
| Parquet | Processed data storage |
| Pandera | Data validation |
| Streamlit | Interactive dashboard |
| Docker | Application containerization |
| Git & GitHub | Version control |
| GitHub Actions | Automated workflow |

## 🚀 Key Features

### 1. Data Foundation
- Import client transaction files.
- Process public market datasets.
- Maintain structured raw and processed data layers.

### 2. Data Quality Management
- Missing value detection.
- Duplicate record detection.
- Data type validation.
- Date and numeric validation.
- Documented cleaning procedures.

### 3. Agricultural Market Analytics
- Commodity-wise market price analysis.
- Market arrival analysis.
- Monthly price trends.
- Market price versus MSP comparison.

### 4. Client Business Analytics
- Client transaction analysis.
- Client–Market Price Gap Analysis.
- Purchase and sales analysis.
- Payment delay analysis, where transaction fields support it.

### 5. Interactive Dashboard
- KPI monitoring.
- Market price visualizations.
- Commodity-wise analysis.
- Monthly performance trends.
- Interactive filters.

## 📊 Data Sources

| Data Source | Description |
|---|---|
| Client Data | Historical transaction records |
| Agmarknet | Public agricultural market data |
| BRD | Client business requirements |

**Data Policy:** Raw client information must remain confidential. Public source data should remain unchanged, with transformations documented separately.

## 📁 Project Structure

```text
HarvestIQ/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── README.md
│
├── docs/
│   ├── design_document.md
│   ├── data_source_note.md
│   ├── data_dictionary.md
│   ├── data_quality_note.md
│   ├── findings_report.md
│   ├── client_requirements.md
│   └── approval_status.md
│
├── sql/
│   └── clean_market_data.sql
│
├── app.py
├── data_loader.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## 💻 Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/sonu633/HarvestIQ.git
```

### Step 2: Open project directory

```bash
cd HarvestIQ
```

### Step 3: Create virtual environment

```bash
python -m venv venv
```

### Step 4: Activate environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Dashboard

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the dashboard.

## 📈 Analysis and KPIs

The dashboard is designed to support the following business metrics:

| KPI | Description |
|---|---|
| Total Transactions | Number of transaction records |
| Total Purchase Value | Total purchase amount |
| Total Sales Value | Total sales amount |
| Average Market Price | Average available market price |
| Market Price Gap | Difference between client and market price |
| Average Payment Delay | Average payment delay in days |

*Display these KPIs only when the required fields are available and calculations have been validated.*

## 📚 Project Documentation

Explore the project documentation:

- `docs/design_document.md` – System design and architecture.
- `docs/data_source_note.md` – Data sources and collection details.
- `docs/data_dictionary.md` – Dataset columns and definitions.
- `docs/data_quality_note.md` – Data quality assessment.
- `docs/findings_report.md` – Business findings and recommendations.
- `docs/client_requirements.md` – Client requirements.
- `docs/approval_status.md` – Review and acceptance status.

## 🔮 Future Scope

- Agricultural price forecasting using Machine Learning.
- Commodity demand prediction.
- Automated data pipelines using Prefect.
- Model tracking using MLflow.
- Prediction API using FastAPI.
- Advanced market intelligence dashboards.

## 👨‍💻 Project Team

**Project:** HarvestIQ Phase 1  
**Prepared by:** HarvestIQ Project Team  
**Developer / Data Analytics Contributor:** Sonu Kumar

**GitHub:** https://github.com/sonu633

## 📌 Project Status

Phase 1 focuses on data foundation, market analytics, validation and dashboard development.

Release: **v1.0.0**

## 📄 License

Add the applicable project license here, subject to project ownership and authorization.

---

⭐ If you find this project useful, consider starring the repository!

**HarvestIQ – Transforming Agricultural Data into Actionable Insights.**








# app.py
🚀 Building interactive, data-driven web applications and dashboards using Python and Streamlit.

# -> Click link below for Dashboard week4
http://localhost:8504/

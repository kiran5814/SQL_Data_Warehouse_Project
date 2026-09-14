# SQL Data Warehouse Project
## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🎯 Project Objectives](#-project-objectives)
- [🏗️ Architecture](#️-architecture)
  - [Data Architecture](#data-architecture)
  - [Data Flow](#data-flow)
  - [Data Integration](#data-integration)
  - [ETL Process](#etl-process)
  - [Bronze Layer](#bronze-layer)
  - [Silver Layer](#silver-layer)
  - [Gold Layer](#gold-layer)
- [📂 Project Structure](#-project-structure)
  - [Folder Description](#folder-description)
- [🛠️ Technologies Used](#️-technologies-used)
- [📊 Data Sources](#-data-sources)
  - [CRM Data](#crm-data)
  - [ERP Data](#erp-data)
- [⚙️ ETL Process](#️-etl-process-1)
  - [1. Extract](#1-extract)
  - [2. Transform](#2-transform)
  - [3. Load](#3-load)
- [📈 Data Model](#-data-model)
  - [Fact Table](#fact-table)
  - [Dimension Tables](#dimension-tables)
- [✅ Data Quality Checks](#-data-quality-checks)
- [💡 Business Value](#-business-value)
- [🚀 Key Skills Demonstrated](#-key-skills-demonstrated)
- [🔮 Future Enhancements](#-future-enhancements)
- [👨‍💻 Author](#-author)

## 📖 Overview

This project demonstrates the design and implementation of a modern SQL Server Data Warehouse using the Medallion Architecture approach (Bronze, Silver, and Gold layers). The solution integrates data from multiple source systems, performs data cleansing and transformation, and delivers analytics-ready datasets for reporting and business intelligence.

The project showcases key Data Engineering and Data Analytics concepts, including ETL development, data modeling, data quality validation, and dimensional modeling.

---

## 🎯 Project Objectives

- Build a scalable SQL Server Data Warehouse.
- Integrate data from multiple source systems.
- Implement ETL pipelines for data ingestion and transformation.
- Ensure data quality through validation and cleansing processes.
- Design analytical data models using a Star Schema.
- Provide business-ready datasets for reporting and decision-making.

---

## 🏗️ Architecture

### Data Architecture
![Data Architecture](DOCS/DATA_ARCHITECTURE.png)

### Data Flow
![Data Flow](DOCS/data_flow.png)

### Data Integration
![Data Integration](DOCS/data_integration.png)

### ETL Process
![ETL](DOCS/ETL.png)

### Bronze Layer
- Raw ingestion layer.
- Stores source data without transformations.
- Preserves original records for auditing and recovery.

### Silver Layer
- Data cleansing and standardization.
- Handles missing values, duplicates, and format inconsistencies.
- Creates trusted and validated datasets.

### Gold Layer
- Business-ready data layer.
- Contains fact and dimension tables.
- Optimized for reporting, dashboards, and analytics.

---

## 📂 Project Structure

```text
SQL_Data_Warehouse_Project/
│
├── docs/
│   ├── DATA_ARCHITECTURE.png
│   ├── ETL.png
│   ├── data_catalog.md
│   ├── data_flow.png
│   ├── data_integration.png
│   ├── data_layers.pdf
│   ├── data_model.png
│   ├── naming_conventions.md
│   └── placeholder
│
├── datasets/
│   ├── source_crm/
│   │   ├── cust_info.csv
│   │   ├── prd_info.csv
│   │   └── sales_details.csv
│   │
│   └── source_erp.csv/
│       ├── CUST_AZ12.csv
│       ├── LOC_A101.csv
│       ├── PX_CAT_G1V2.csv
│       └── placeholder
│
├── scripts/
│   ├── bronze/
│   │   ├── ddl_bronze.sql
│   │   └── proc_load_bronze.sql
│   │
│   ├── silver/
│   │   ├── ddl_silver.sql
│   │   └── proc_load_silver.sql
│   │
│   ├── gold/
│   │   └── ddl_gold.sql
│   │
│   ├── init_database.sql
│   └── placeholder
│
├── tests/
│   ├── quality_checks_gold.sql
│   ├── quality_checks_silver.sql
│   └── placeholder
│
├── LICENSE
└── README.md
```
### Folder Description

| Folder | Purpose |
|----------|----------|
| `docs` | Project documentation, architecture diagrams, data model, and naming conventions |
| `datasets` | Source CRM and ERP datasets used for ETL processing |
| `scripts` | SQL scripts for database initialization, ETL pipelines, and data warehouse layers |
| `tests` | Data quality validation and testing scripts |
| `README.md` | Project overview and documentation |
| `LICENSE` | Project license information |
---

## 🛠️ Technologies Used

- SQL Server
- T-SQL
- ETL Development
- Data Warehousing
- Data Modeling
- Star Schema Design
- Git & GitHub

---

## 📊 Data Sources

### CRM Data
- Customer information
- Product details
- Sales transactions

### ERP Data
- Customer master records
- Product categories
- Business operational data

---

## ⚙️ ETL Process

### 1. Extract
- Load raw CRM and ERP datasets into the Bronze Layer.

### 2. Transform
- Clean and standardize source data.
- Remove duplicates.
- Handle missing values.
- Validate business rules.

### 3. Load
- Populate Silver Layer tables.
- Create Gold Layer fact and dimension tables.

---

## 📈 Data Model

The Gold Layer follows a Star Schema design.

### Fact Table
- Fact Sales

### Dimension Tables
- Dim Customer
- Dim Product


This structure enables fast analytical queries and reporting.

---

## ✅ Data Quality Checks

The project includes validation processes to ensure:

- No duplicate records
- Valid primary keys
- Consistent date formats
- Accurate business calculations
- Complete and reliable data

---

## 💡 Business Value

This Data Warehouse supports:

- Sales Performance Analysis
- Customer Segmentation
- Product Performance Tracking
- Trend Analysis
- Business Intelligence Reporting

---

## 🚀 Key Skills Demonstrated

- SQL Development
- Data Warehousing
- ETL Pipeline Design
- Data Modeling
- Data Cleansing
- Data Validation
- Star Schema Design
- Business Intelligence Concepts

---

## 🔮 Future Enhancements

- Incremental Data Loading
- SQL Server Agent Scheduling
- Power BI Dashboard Integration
- Data Pipeline Automation
- Query Performance Optimization

---

## 👨‍💻 Author

**Kiran**

Aspiring Data Analyst | SQL | Excel | Power BI

GitHub: https://github.com/kiran5814

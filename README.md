# From CRM and ERP files to a sales warehouse

**SQL Server · T-SQL · ETL · Dimensional modeling**

Can sales analysts join orders to customers and products without duplicating revenue? I built a three-layer warehouse to resolve customer histories, normalize product identifiers and expose a consistent order-line dataset.

![Warehouse architecture](DOCS/DATA_ARCHITECTURE.png)

## Follow a sales line

| Layer | Data decision | Implementation |
|---|---|---|
| Bronze | Load six source files into separate tables. Keep the original identifiers for tracing issues. | [Tables](scripts/bronze/ddl_bronze.sql) · [Loader](scripts/bronze/proc_load_bronze.sql) |
| Silver | Keep the latest customer record per ID with ROW_NUMBER. Use LEAD to derive product version end dates. Reconcile sales with quantity and price. | [Tables](scripts/silver/ddl_silver.sql) · [Transformations](scripts/silver/proc_load_silver.sql) |
| Gold | Join the current product and customer dimensions to each sales line using left joins so unmatched lines are still visible. | [Three views](scripts/gold/ddl_gold.sql) |

![Gold fact and dimension relationships](DOCS/data_model.png)

## Source checks

| System | Input rows |
|---|---|
| CRM | 18,494 customer records · 397 product versions · 60,398 sales lines |
| ERP | 18,484 customer attributes · 18,484 locations · 37 product categories |

Run `python verify.py` from this directory to check file counts, field widths and the six loader paths using Python 3. The counts describe source rows. Multiple versions can represent one business entity.

## Run in SQL Server Management Studio

> **Use a disposable SQL Server instance.** The initialization script drops an existing DataWarehouse database. Both loaders truncate their target tables on each run.

1. Place the checkout at `C:\sql\SQL_Data_Warehouse_Project` on the SQL Server host or edit the six FROM paths in the bronze loader. Grant the database service read access to the CSV files.
2. Review [init_database.sql](scripts/init_database.sql) before running it. Select DataWarehouse for subsequent scripts. Use SQL Server 2017 or later for TRIM.
3. Run the Bronze table script, then its loader definition. Execute `EXEC bronze.load_bronze;` and verify counts before continuing.
4. Run the Silver table script and loader definition. Execute `EXEC silver.load_silver;` and inspect the [Silver checks](tests/quality_checks_silver.sql).
5. Create the Gold views. Run [key and orphan checks](tests/quality_checks_gold.sql) and [sales reconciliation](tests/reconcile.sql). Investigate unexpected join expansion before using a dashboard.

## Why these checks matter

One duplicate dimension match can turn a single sale into two rows. Comparing both row count and total sales between Silver and Gold catches changes that checking only the final total could miss. The model uses current product attributes for historical sales. Historical point-in-time analysis would require a date-range join.

[Data flow](DOCS/data_flow.png) · [Integration](DOCS/data_integration.png) · [ETL diagram](DOCS/ETL.png) · [Data catalog](DOCS/data_catalog.md) · [Naming conventions](DOCS/naming_conventions.md) · [Sales analytics project](https://github.com/kiran5814/SQL_Data_Analytics_Project)


---

**Katta Satya Chandra Kiran** · [Portfolio](https://kiran5814.github.io/) · [LinkedIn](https://www.linkedin.com/in/satya-chandra-kiran-katta-b49a84286)

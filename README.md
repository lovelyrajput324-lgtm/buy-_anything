Buy Anything — Azure Databricks ETL Pipeline

End-to-end cloud data engineering pipeline built with **Azure Data Lake Storage (`tatastorage12`)**, **Databricks**, and **PySpark / Delta Lake** following a Medallion architecture (Bronze → Silver → Gold).

## Repository Contents

* `buy anything_sales.csv` — Source sales dataset
* `Silver.py` — Reads raw data from the `bronz` container, standardizes text columns (`initcap`), drops null/duplicate records, and writes Parquet data to `silver/silverdata`
* `golddimcustomer` — Builds/updates the Gold dimension table (`gold/dim_Customer`)
* `dimproduct` — Builds/updates the Gold product dimension (`gold/dim_product`)
* `dimdate` — Builds/updates the Gold date dimension
* `dimsales` — Builds/updates the Gold sales region dimension
* `factsale` — Builds/updates the Gold sales fact table

## Configuration Note

Replace `"<YOUR_STORAGE_KEY>"` with your Azure Storage Account access key before running the notebooks in Databricks.

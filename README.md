# RetailQ: End-to-End Data Platform on Databricks

RetailQ is an end-to-end data platform built on Databricks. It ingests retail data from three different sources (PostgreSQL, Salesforce and files in Blob Storage), cleans it with data quality rules, models it with the Medallion Architecture, defines business metrics in a governed semantic layer, and serves it through a Databricks dashboard and a Genie space for natural-language analytics.

<img width="1536" height="1024" alt="RetailQ_Data_Platform_Architecture_" src="https://github.com/user-attachments/assets/cf9d7ad9-eaa6-4311-a0e5-155c87c94308" />


## Data Sources

| Source | Type | Approx. records | Ingestion method | Bronze location |
|---|---|---|---|---|
| PostgreSQL | Relational database (product catalog, inventory) | ~1,000,000 | Lakeflow Connect | `retail_q.postgres_bronze` |
| Salesforce | SaaS application (accounts, opportunities) | ~100,000 | Lakeflow Connect | `retail_q.salesforce_to_bronze` |
| Blob Storage | CSV files (sales transactions) | ~2,000,000 | Auto Loader | `retail_q.bronze` |

Each source contributes multiple tables. Total: roughly 3.1 million records.


## Architecture and Pipeline Flow

**Ingestion**
- Lakeflow Connect pulls tables from PostgreSQL and Salesforce into Bronze.
- Auto Loader (`cloudFiles`, CSV) incrementally loads transaction files from a Unity Catalog volume into `retail_q.bronze.transaction`.

**Silver** (`retail_q.silver`): built with Delta Live Tables
| Table | Source | What the pipeline does |
|---|---|---|
| `account` | Salesforce | Trims and uppercases customer names, sets missing industry to UNKNOWN, adds an `is_active` flag from the record end date |
| `opportunity` | Salesforce | Renames columns and adds a `deal_size` bucket: ENTERPRISE (> 100,000), MID_MARKET (> 25,000), SMALL |
| `product_catlog` | PostgreSQL | Standardises text, defaults missing brand and subcategory, and adds a price category |
| `inventory` | PostgreSQL | Adds `inventory_status`: LOW_STOCK when stock is below the reorder level, otherwise HEALTHY |
| `transaction` | Blob Storage | Casts quantity and prices, calculates `gross_amount`, and parses the transaction timestamp |

**Gold** (`retail_q.gold`)
| Table | Description |
|---|---|
| `dim_customer` | Active, non-deleted customers from Salesforce accounts |
| `dim_product` | Product attributes: category, brand, unit price, supplier |
| `fact_inventory` | Stock levels and inventory status |
| `facts_sales` | Transactions joined to opportunities, with customer, date and payment attributes |
| `calendar` | Generated date dimension (year, quarter, month, week, weekend flags) |

**Semantic layer** (`retail_q.semantic_retailq.metric_view`)

A Unity Catalog Metric View on `facts_sales`, joined to the product, customer and calendar dimensions, so every dashboard and Genie question uses the same definitions.
- Dimensions: Transaction Month, Product Category, Sales Channel, Payment Mode, Customer Industry
- Measures: Total Revenue, Total Quantity Sold, Total Discount, Transaction Count, Average Order Value

**Consumption:** a Databricks dashboard and a Genie space built on the Metric View.

**Orchestration and governance:** Databricks Jobs runs the pipelines on a schedule [add schedule]. Unity Catalog provides access control and lineage across the `retail_q` catalog.

## Data Quality Rules

DLT expectations are applied at the Silver layer. Records that fail an "drop" rule are removed; the other rules are tracked in the pipeline's quality metrics.

| Table | Drop rules | Tracked rules |
|---|---|---|
| `account` | id is not null | name is not null |
| `opportunity` | id is not null | name not null, amount is non-negative, probability within 0-100, valid stage |
| `product_catlog` | product id and name not null, unit price not negative | none |
| `inventory` | inventory id not null | stock is non-negative, product id and store id not null |
| `transaction` | transaction id not null | quantity above 0, price and discount non-negative, product id not null, valid payment mode |

## Tech Stack

Databricks, Lakeflow Connect, Auto Loader, Delta Live Tables, PySpark, Spark SQL, Delta Lake, Unity Catalog, Metric Views, Databricks Dashboards, Genie, Databricks Jobs, PostgreSQL, Salesforce



## Results

- Ingested about 3.1 million records across three sources.


## Repository Structure

```
retailq-databricks-data-platform/
├── architecture/
├── 01_ingestion/          # Auto Loader: blob to bronze
├── 02_bronze_to_silver/   # account, opportunity, product catalog, inventory, transaction
├── 03_silver_to_gold/     # dimensions and sales fact
├── 04_semantic_layer/     # Metric View definition
├── 05_calendar/           # calendar dimension
└── README.md
```

## How to Run

1. Create a Databricks workspace and the `retail_q` catalog with the schemas `bronze`, `postgres_bronze`, `salesforce_to_bronze`, `silver`, `gold` and `semantic_retailq`.
2. Set up the PostgreSQL and Salesforce connections with Lakeflow Connect. **Credentials are not stored in this repository.**
3. Upload the transaction CSV files to the Unity Catalog volume `retail_q/volume/blob_source/transaction_source/`.
4. Create DLT pipelines for the ingestion, Silver and Gold code, and run them in that order.
5. Run the calendar notebook with a start and end date, then create the Metric View.
6. Open the dashboard and the Genie space.


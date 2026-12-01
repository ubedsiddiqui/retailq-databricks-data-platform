# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE VIEW retail_q.semantic_retailq.metric_view
# MAGIC WITH METRICS
# MAGIC LANGUAGE YAML
# MAGIC AS $$
# MAGIC version: 1.1
# MAGIC source: retail_q.gold.facts_sales
# MAGIC comment: Comprehensive retail analytics metric view covering sales, products, and customers
# MAGIC joins:
# MAGIC   - name: product
# MAGIC     source: retail_q.gold.dim_product
# MAGIC     on: source.product_id = product.product_id
# MAGIC   - name: customer
# MAGIC     source: retail_q.gold.dim_customer
# MAGIC     on: source.customer_id = customer.customer_id
# MAGIC   - name: calendar
# MAGIC     source: retail_q.gold.dim_calendar
# MAGIC     on: source.transaction_date = calendar.date
# MAGIC dimensions:
# MAGIC   - name: Transaction Month
# MAGIC     expr: calendar.year_month
# MAGIC     display_name: Transaction Month
# MAGIC     comment: Month of the transaction in YYYY-MM format
# MAGIC     synonyms:
# MAGIC       - month
# MAGIC       - sales month
# MAGIC   - name: Product Category
# MAGIC     expr: product.category
# MAGIC     display_name: Product Category
# MAGIC     comment: Category of the product sold
# MAGIC     synonyms:
# MAGIC       - category
# MAGIC   - name: Sales Channel
# MAGIC     expr: source.sales_channel
# MAGIC     display_name: Sales Channel
# MAGIC     comment: Channel through which the sale was made (Online/Store)
# MAGIC     synonyms:
# MAGIC       - channel
# MAGIC   - name: Payment Mode
# MAGIC     expr: source.payment_mode
# MAGIC     display_name: Payment Mode
# MAGIC     comment: Method of payment used for the transaction
# MAGIC     synonyms:
# MAGIC       - payment method
# MAGIC   - name: Customer Industry
# MAGIC     expr: customer.industry
# MAGIC     display_name: Customer Industry
# MAGIC     comment: Industry sector of the customer
# MAGIC     synonyms:
# MAGIC       - industry
# MAGIC       - customer sector
# MAGIC measures:
# MAGIC   - name: Total Revenue
# MAGIC     expr: SUM(CAST(source.selling_price AS DECIMAL(18,2)))
# MAGIC     display_name: Total Revenue
# MAGIC     comment: Sum of all selling prices
# MAGIC     format:
# MAGIC       type: currency
# MAGIC       currency_code: USD
# MAGIC       decimal_places:
# MAGIC         type: exact
# MAGIC         places: 2
# MAGIC     synonyms:
# MAGIC       - revenue
# MAGIC       - sales
# MAGIC   - name: Total Quantity Sold
# MAGIC     expr: SUM(CAST(source.quantity AS INT))
# MAGIC     display_name: Total Quantity Sold
# MAGIC     comment: Total number of items sold
# MAGIC     format:
# MAGIC       type: number
# MAGIC       decimal_places:
# MAGIC         type: exact
# MAGIC         places: 0
# MAGIC     synonyms:
# MAGIC       - quantity
# MAGIC       - units sold
# MAGIC   - name: Total Discount
# MAGIC     expr: SUM(CAST(source.discount_amount AS DECIMAL(18,2)))
# MAGIC     display_name: Total Discount
# MAGIC     comment: Total discount amount given
# MAGIC     format:
# MAGIC       type: currency
# MAGIC       currency_code: USD
# MAGIC       decimal_places:
# MAGIC         type: exact
# MAGIC         places: 2
# MAGIC     synonyms:
# MAGIC       - discounts
# MAGIC   - name: Transaction Count
# MAGIC     expr: COUNT(1)
# MAGIC     display_name: Transaction Count
# MAGIC     comment: Number of transactions
# MAGIC     format:
# MAGIC       type: number
# MAGIC       decimal_places:
# MAGIC         type: exact
# MAGIC         places: 0
# MAGIC     synonyms:
# MAGIC       - number of transactions
# MAGIC       - order count
# MAGIC   - name: Average Order Value
# MAGIC     expr: MEASURE(`Total Revenue`) / MEASURE(`Transaction Count`)
# MAGIC     display_name: Average Order Value
# MAGIC     comment: Average revenue per transaction
# MAGIC     format:
# MAGIC       type: currency
# MAGIC       currency_code: USD
# MAGIC       decimal_places:
# MAGIC         type: exact
# MAGIC         places: 2
# MAGIC     synonyms:
# MAGIC       - AOV
# MAGIC       - avg order value
# MAGIC $$
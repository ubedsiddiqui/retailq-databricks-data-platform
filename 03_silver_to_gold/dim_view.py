import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F


@dlt.table(
    name ="retail_q.gold.dim_customer",
    comment = "view of customer"

)

def dim_customer():
   

    return spark.sql("""
                  select 
                   id as customer_id,
                   Customer_Name as customer_name,
                   

                    BillingCity as Billingcity,
                    BillingState as Billingstate,
                    billing_country as Billing_country,

                   phone,
                   website,

                   industry,
                   
                   number_of_employees,

                   description

                 FROM retail_q.silver.account

                 WHERE is_deleted = false and is_active=true;

   
                 
                 """)
    


@dlt.table(
    name ="retail_q.gold.dim_product",
    comment = "view of product"

)

def dim_product():
    return spark.sql("""
        SELECT
            product_id,
            product_name,
            category,
            subcategory,
            brand,
            unit_price,
            supplier_name,
            launch_date,
            updated_at
        FROM retail_q.silver.product_catlog
       
    """)




@dlt.table(
    name ="retail_q.gold.fact_inventory",
    comment = "view of inventory"

)

def fact_inventory():
    return spark.sql("""
        SELECT
            inventory_id,
            product_id,
            stock_quantity,
            reorder_level,
            inventory_status,
            warehouse_location,
            last_stock_update
        FROM retail_q.silver.inventory
    """)















        
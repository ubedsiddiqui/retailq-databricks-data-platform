import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F


@dlt.table(
    name = "inventory",
    comment = "clean data from postgrase"
)

@dlt.expect_or_drop("inventory_id_not_null", "inventory_id IS NOT NULL")
@dlt.expect("valid_stock_quantity", "stock_quantity >= 0")
@dlt.expect("product id is not null", "product_id IS NOT NULL")
@dlt.expect("store id is not null", "store_id IS NOT NULL")
def inventory():
    df = spark.readStream.table("retail_q.postgres_bronze.inventory")

    df=df.select(F.col("inventory_id"),
              F.col("product_id"),
              F.col("store_id"),
              F.col("stock_quantity"),
              F.col("reorder_level"),
              F.when(col("stock_quantity") < col("reorder_level"), "LOW_STOCK").
              otherwise("HEALTHY").alias("inventory_status"),
              F.col("warehouse_location"),
              F.col("last_stock_update"),
              
              )

    return df 
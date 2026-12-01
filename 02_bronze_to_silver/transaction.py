import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F


@dlt.table(
    name = "transaction",
    comment= "This is a transaction table from blob"
)

@dlt.expect_or_drop("non-null transaction_id", "transaction_id IS NOT NULL")
@dlt.expect("valid quantity", "quantity > 0")
@dlt.expect("valid selling_price", "selling_price >= 0")
@dlt.expect("valid discount_amount", "discount_amount >= 0")
@dlt.expect("non-null product_id", "product_id IS NOT NULL")
@dlt.expect("valid payment_mode",
           "payment_mode IN ('UPI','Card','Cash','Net Banking')")




def transaction():
    df = spark.read.table("retail_q.bronze.transaction")

    df.select( F.col("transaction_id"),
        F.col("opportunity_name"),
        F.col("product_id"),
        F.col("store_id"),
        F.col("quantity").cast("int"),
        F.col("selling_price").cast("int"),
        (F.col("quantity").cast("int") * F.col("selling_price").cast("int")).alias("gross_amount"),
        F.col("discount_amount").cast("int"),
        F.to_timestamp(F.col("transaction_timestamp"), "dd-MMM-yyyy hh.mm.ss a").alias("transaction_timestamp"),
        F.col("payment_mode"),
        F.col("sales_channel"))
    
    return df



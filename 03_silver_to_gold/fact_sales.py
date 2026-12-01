import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F
from pyspark.sql.functions import upper, trim, sum as _sum, countDistinct, col


@dlt.table(name = "retail_q.gold.facts_sales",
           comment = "joined opportunities and accounts")

def sales():

    transactions_df = spark.read.table("retail_q.silver.transaction")
    opportunity_df = spark.read.table("retail_q.silver.opportunity")  




    joined_df = transactions_df.alias("t").join(
        opportunity_df.alias("o"),
        upper(trim(transactions_df.opportunity_name)) == upper(trim(opportunity_df.name)),
        how="left"
    )

  







    select_df = joined_df.select(
                "t.transaction_id",
        "t.opportunity_name",
        "t.product_id",
        "t.store_id",
        "t.quantity",
        "t.selling_price",
        "t.discount_amount",
        "t.transaction_timestamp",
        to_date(col("t.transaction_timestamp"), "dd-MMM-yyyy hh.mm.ss a").alias("transaction_date"),
        "t.payment_mode",
        "t.sales_channel",
        "o.name",
        "o.stage_name",
        "o.owner_id",
        "o.amount",
        col("o.account_id").alias("customer_id")
    )

    return select_df



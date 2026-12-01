import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *


@dlt.table(
    name = "retail_q.silver.product_catlog",
    comment = "product catlog table"
)

@dlt.expect_or_drop("product id is not null", "Product_id IS NOT NULL")
@dlt.expect_or_drop("product name is not null", "product_name IS NOT NULL")
@dlt.expect_or_drop("unit price is not negitive", "unit_price >= 0")

def product_catlog():
    df = spark.readStream.table("retail_q.postgres_bronze.product_catalog")
    return (
        df.withColumn("Product_id",upper(trim(col("product_id"))))
          .withColumn("product_name",upper(trim(col("product_name"))))
          .withColumn("category", upper(trim(col("category"))))
          .withColumn("subcategory", when(col("subcategory").isNotNull(), initcap(trim(col("subcategory")))).otherwise(lit("unknows")))
              
          .withColumn("brand", when(col("brand").isNotNull(), initcap(trim(col("brand")))).otherwise(lit("unknows")))
          .withColumn("unit_price", round(col("unit_price"), 2))
          .withColumn("price_category", when(col("unit_price") > 50000, lit("PREMIMUM")).when(col("unit_price") > 10000, lit("MID RANGE")).otherwise(lit("BUDGETS")))

          .withColumnRenamed("__START_AT", "start_at")
          .withColumnRenamed("__END_AT", "end_at")

          .withColumn("Is_active", when(col("start_at").isNull(), lit(True)).otherwise(lit(False)))

          .withColumn("current_timestamp_col", current_timestamp())
    )

    
    










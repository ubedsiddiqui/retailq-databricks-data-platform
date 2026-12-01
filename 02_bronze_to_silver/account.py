import dlt 
from pyspark.sql import * 
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F

@dlt.table(
    name = "account",
    comment = "data come from salesforce and clean here"
)
@dlt.expect_or_drop("id is not null","id IS NOT NULL" )
@dlt.expect("name is not null","Customer_Name IS NOT NULL" )

def account_clean():
    df = spark.readStream.table("retail_q.salesforce_to_bronze.account")

    df=df.select(F.col("id") .alias("id"),
              F.col("IsDeleted") .alias("is_deleted"),
              F.upper(F.trim(F.col("name"))) .alias("Customer_Name"),
              F.col("ParentId") .alias ("ParentId"),
              F.col("BillingCity") .alias("BillingCity"),
              F.col("BillingState") .alias("BillingState"),
              F.col("BillingPostalCode") .alias("BillingPostalCode"),
              F.col("BillingCountry") .alias("billing_country"),
              F.col("ShippingCity") .alias("shipping_city"),
              F.col("ShippingState") .alias("shipping_state"),
              F.col("ShippingPostalCode") .alias("Shipping_postalcode"),
              F.col("Phone") .alias("phone"),
              F.col("Website").alias("website"),
              F.coalesce(F.col("Industry") , F.lit("UNKNOWN")) .alias("industry"),
              F.col("NumberOfEmployees") .alias ("number_of_employees"),
              F.col("Description") .alias ("description"),
              F.when(F.col("__END_AT").isNull() , True).otherwise(False) .alias("is_active"))
    return df

    

              
    
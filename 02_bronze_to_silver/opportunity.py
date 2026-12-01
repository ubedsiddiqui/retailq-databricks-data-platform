import dlt 
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F



@dlt.expect_or_drop("non-null id", "id IS NOT NULL")
@dlt.expect("non-null name", "name IS NOT NULL")
@dlt.expect("valid amount", "amount IS NULL OR amount >= 0")
@dlt.expect("valid probability", "probability IS NULL OR (probability >= 0 AND probability <= 100)")
@dlt.expect("valid stage",
           "stage_name IN ('Prospecting','Closed Won','Closed Lost')")



@dlt.table(name = "opportunity",
           comment = "This is the table for opportunity")


def opportunity():
  
  df = spark.readStream.table("retail_q.salesforce_to_bronze.opportunity")

  df = df.select(F.col("Id").alias("id"),
        F.col("IsDeleted").alias("is_deleted"),
        F.col("AccountId").alias("account_id"),
        F.col("Name").alias("name"),
        F.col("Description").alias("description"),
        F.col("StageName").alias("stage_name"),
        F.col("Amount").alias("amount"),
        F.when(col("Amount") > 100000 ,"ENTERPRISE")
         .when(col("Amount") > 25000 , "MID_MARKET")
         .otherwise("SMALL").alias("deal_size"),
                F.col("Probability").alias("probability"),
        F.col("CloseDate").alias("close_date"),
        F.col("Type").alias("type"),
        F.col("NextStep").alias("next_step"),
        F.col("LeadSource").alias("lead_source"),
        F.col("IsClosed").alias("is_closed"),
        F.col("IsWon").alias("is_won"),
        F.col("ForecastCategory").alias("forecast_category"),
        F.col("OwnerId").alias("owner_id"),
        F.col("CreatedDate").alias("created_date"),
        F.col("LastModifiedDate").alias("last_modified_date"))
  


  return df
  




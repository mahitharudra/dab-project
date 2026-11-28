# Databricks notebook source
dbutils.widgets.text("environment_name", "")

# COMMAND ----------

env_name = dbutils.widgets.get("environment_name")

# COMMAND ----------

print(f"environment name is {env_name}")

# COMMAND ----------

from pyspark.sql.functions import current_timestamp

orders_df = (
    spark.read
        .format("csv")
        .option("header", "true")
        .option("inferSchema", "true")
        .load("abfss://retail@ttmystorageaccount001.dfs.core.windows.net/input/orders")
);

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {env_name}_bronze")

(
    orders_df
        .withColumn("ingestion_time", current_timestamp())
        .write
        .format("delta")
        .mode("append")
        .saveAsTable(f"{env_name}_bronze.orders")
);


# COMMAND ----------

display(spark.sql(f"select * from {env_name}_bronze.orders"))

# COMMAND ----------


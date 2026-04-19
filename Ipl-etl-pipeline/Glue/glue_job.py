from awsglue.context import GlueContext
from pyspark.context import SparkContext
from awsglue.job import Job
from pyspark.sql.functions import col

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

df = spark.read.option("header", "true").csv("s3://ipl-auto-upload-pipeline/raw/")

df_clean = df.select(
    col("Winning team").alias("winner"),
    col("runners up").alias("runner_up"),
    col("Final Venue").alias("venue"),
    col("Year").alias("year")
)

df_clean.write.mode("overwrite") \
    .partitionBy("year") \
    .parquet("s3://ipl-auto-clean-pipepline/processed/")

job.commit()
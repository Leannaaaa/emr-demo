# job.py
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("emr-demo").getOrCreate()

df = spark.createDataFrame(
    [(1, "Alice"), (2, "Bob")],
    ["id", "name"]
)

df.write.mode("overwrite").csv(
    "s3://your-emr-jobs-bucket/output/demo_result/"
)

df.show()

spark.stop()

from pyspark.sql import SparkSession
from pyspark.sql.functions import split

def main():
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("LogPipelineETL") \
        .getOrCreate()

    # Read logs from HDFS
    df = spark.read.text("hdfs://localhost:9000/user/bigdata/flume-logs/")

    # Extract schema from unstructured text
    df_split = df.withColumn("date", split(df["value"], " ").getItem(0)) \
                 .withColumn("time", split(df["value"], " ").getItem(1)) \
                 .withColumn("level", split(df["value"], " ").getItem(2))

    # Group by Log Level and Count
    log_counts = df_split.groupBy("level").count()

    # Show results in terminal for verification
    log_counts.show()

    # Convert to Pandas and save to local CSV for the visualization script
    pdf = log_counts.toPandas()
    pdf.to_csv("log_counts.csv", index=False)
    
    # Stop the Spark session
    spark.stop()

if __name__ == "__main__":
    main()

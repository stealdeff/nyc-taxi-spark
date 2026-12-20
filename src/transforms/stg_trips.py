from pyspark.sql import DataFrame, functions as F

KEEP_COLUMNS = [
    "VendorID",
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
    "passenger_count",
    "trip_distance",
    "RatecodeID",
    "PULocationID",
    "DOLocationID",
    "payment_type",
    "fare_amount",
    "tip_amount",
    "tolls_amount",
    "total_amount",
    "congestion_surcharge",
    "Airport_fee",
    "cbd_congestion_fee",
    "request_source",
]

def build_stg_trips(df: DataFrame, month: str) -> DataFrame:
     
    month_start = F.to_timestamp(F.lit(f"{month}-01 00:00:00"))
    month_end = F.add_months(month_start, 1)

    return (
        df.select(*KEEP_COLUMNS)
        .withColumn("passenger_count", F.col("passenger_count").cast("int"))
        .withColumn("RatecodeID", F.col("RatecodeID").cast("int"))
        .withColumn("pickup_date", F.to_date("tpep_pickup_datetime"))
        .withColumn("pickup_hour", F.hour("tpep_pickup_datetime"))
        .withColumn(
            "trip_duration_min",
            F.round(
                (F.unix_timestamp("tpep_dropoff_datetime") - F.unix_timestamp("tpep_pickup_datetime")) / 60,
                1,
            ),
        )
        .filter((F.col("tpep_pickup_datetime") >= month_start) & (F.col("tpep_pickup_datetime") < month_end))
        .filter(F.col("tpep_dropoff_datetime") > F.col("tpep_pickup_datetime"))
        .filter((F.col("trip_distance") > 0) & (F.col("trip_distance") <= 200))
        .filter(F.col("total_amount") > 0)
        .filter(F.col("trip_duration_min").between(1, 1440))
    )
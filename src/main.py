from pathlib import Path

from src.spark import get_spark

RAW_DIR = Path("C:/Users/ykamn/PROJECTS/Data Engenering/nyc-taxi-spark/data/raw/yellow_tripdata")
FILE = RAW_DIR / "yellow_tripdata_2026-09.parquet"


def main() -> None:
    spark = get_spark()

    df = spark.read.parquet(str(FILE))
    df.printSchema()

    df.select(
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime",
        "PULocationID",
        "DOLocationID",
        "trip_distance",
        "total_amount",
        "payment_type",
        "cbd_congestion_fee",
    ).show(10, truncate=False)

    print("rows:", df.count())
    spark.stop()


if __name__ == "__main__":
    main()
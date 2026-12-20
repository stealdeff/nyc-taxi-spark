#Аггрегаты по дням
from pyspark.sql import DataFrame, functions as F


def build_daily_trips(stg: DataFrame) -> DataFrame:
    return (
        stg.groupBy("pickup_date")
        .agg(
            F.count("*").alias("trips_cnt"),
            F.sum("passenger_count").alias("passengers"),
            F.round(F.sum("total_amount"), 2).alias("total_revenue"),
            F.round(F.avg("trip_distance"), 2).alias("avg_distance_mi"),
            F.round(F.avg("total_amount"), 2).alias("avg_total"),
            F.round(F.avg("tip_amount"), 2).alias("avg_tip"),
            F.round(F.avg("trip_duration_min"), 1).alias("avg_duration_min"),
        )
        .orderBy("pickup_date")
    )

from pyspark.sql import DataFrame, functions as F
from pyspark.sql.functions import  desc
from pyspark.sql.window import Window


def build_top_pickup_zones(stg: DataFrame,zones:DataFrame) -> DataFrame:
    zone_cnt= (
        stg.join(zones, stg.PULocationID==zones.LocationID, "left")
        .groupBy(zones.Zone,zones.service_zone,zones.Borough,stg.pickup_date)
        .agg(
                    F.count("*").alias("trips_cnt")
                )
       #.where(stg.passenger_count is not null)
    )
    w = Window.partitionBy("pickup_date").orderBy(F.desc("trips_cnt"))
    ranked = zone_cnt.withColumn("rn", F.row_number().over(w))
    return (ranked.filter(F.col("rn")<=10)
    .select("pickup_date", "rn", "Zone", "Borough", "service_zone", "trips_cnt")
    .orderBy(desc("pickup_date"),F.col("rn"))
    )
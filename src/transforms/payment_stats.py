from pyspark.sql import DataFrame, functions as F
from pyspark.sql.functions import  desc
def build_payment_stats(stg: DataFrame) -> DataFrame:
    return (
        stg.groupBy("payment_type")
        .agg(
            F.count("*").alias("trips_cnt"),
            F.round(F.sum("total_amount"), 2).alias("total_revenue"),
            F.round(F.avg("tip_amount"), 2).alias("avg_tip"),
            F.when(F.col("payment_type") == 0, "Flex Fare trip")
             .when(F.col("payment_type") == 1, "Credit card")
             .when(F.col("payment_type") == 2, "Cash")
             .when(F.col("payment_type") == 3, "No charge")
             .when(F.col("payment_type") == 4, "Dispute")
             .when(F.col("payment_type") == 5, "Unknown")
             .when(F.col("payment_type") == 6, "Voided trip")
             .alias("payment_type_desc")

        )
       .orderBy(desc("trips_cnt"))
    )
        
     
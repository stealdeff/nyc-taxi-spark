from pyspark.sql import DataFrame, functions as F
from pyspark.sql.functions import  desc
def build_payment_stats(stg: DataFrame) -> DataFrame:
    return (
        stg.groupBy("payment_type")
        .agg(
            F.count("*").alias("trips_cnt"),
            F.round(F.sum("total_amount"), 2).alias("total_revenue"),
            F.round(F.avg("tip_amount"), 2).alias("avg_tip"),
            
        )
       .orderBy(desc("trips_cnt"))
    )
        
     
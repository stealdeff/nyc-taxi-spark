# from pathlib import Path

# from src.spark import get_spark

# RAW_DIR = Path("C:/Users/ykamn/PROJECTS/Data Engenering/nyc-taxi-spark/data/raw/yellow_tripdata")
# FILE = RAW_DIR / "yellow_tripdata_2026-09.parquet"


# def main() -> None:
#     spark = get_spark()

#     df = spark.read.parquet(str(FILE))
#     df.printSchema()

#     df.select(
#         "tpep_pickup_datetime",
#         "tpep_dropoff_datetime",
#         "PULocationID",
#         "DOLocationID",
#         "trip_distance",
#         "total_amount",
#         "payment_type",
#         "cbd_congestion_fee",
#     ).show(10, truncate=False)

#     print("rows:", df.count())
#     spark.stop()


# if __name__ == "__main__":
#     main()

import os
from pathlib import Path
os.environ.setdefault("JAVA_HOME", r"C:\Program Files\Microsoft\jdk-17.0.21.103-hotspot")

from src.factory.extractor import RawTripsExtractor
from src.factory.loader_factory import get_sink_source
from src.transforms.stg_trips import build_stg_trips
from src.transforms.payment_stats import build_payment_stats
from src.transforms.daily_trips import build_daily_trips
from src.transforms.top_pickup_zones import build_top_pickup_zones 
from src.factory.reader_factory import get_data_source
from src.config import load_config, resolve

def main() -> None:
    raw = RawTripsExtractor().extract()["raw_trips"]
    stg = build_stg_trips(raw, "2026-09")
    
    daily = build_daily_trips(stg)
    daily.show(31, truncate=False)
    print("days:", daily.count())
    payment = build_payment_stats(stg)
    payment.show(truncate=False)
    
    
    
    cfg = load_config()
    zones = get_data_source("csv", resolve(cfg["sources"]["zones"]["path"])).get_df()
    top_zones=build_top_pickup_zones(stg,zones)
    top_zones.show(60, truncate=False)
    
    
    
    out_marts = Path(resolve(cfg["paths"]["daily_trips"]))
    out_marts.mkdir(parents=True, exist_ok=True)
    out_stg = Path(resolve(cfg["paths"]["stg_trips"]))
    out_stg.mkdir(parents=True, exist_ok=True)
    out_payment=Path(resolve(cfg["paths"]["payment_stats"]))
    out_payment.mkdir(parents=True, exist_ok=True)
    out_top_pickup_zones=Path(resolve(cfg["paths"]["top_pickup_zones"]))
    out_top_pickup_zones.mkdir(parents=True, exist_ok=True)
    
    # daily.toPandas().to_parquet(out_marts / "daily_trips.parquet", index=False)
    # stg.toPandas().to_parquet(out_stg / "stg_trips.parquet", index=False)
    # payment.toPandas().to_parquet(out_payment / "payment_stats.parquet", index=False)
    # top_zones.toPandas().to_parquet(out_top_pickup_zones / "top_pickup_zones.parquet", index=False)
    
    get_sink_source("local", daily, resolve(cfg["paths"]["daily_trips"]), "overwrite").load_df()
    get_sink_source("local", payment, resolve(cfg["paths"]["payment_stats"]), "overwrite").load_df()
    get_sink_source("local", top_zones, resolve(cfg["paths"]["top_pickup_zones"]), "overwrite").load_df()
    get_sink_source("local", stg, resolve(cfg["paths"]["stg_trips"]), "overwrite").load_df()
    
if __name__ == "__main__":
    main()
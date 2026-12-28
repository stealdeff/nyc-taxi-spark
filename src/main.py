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
from  src.loaders import get_loader
def main() -> None:
    cfg = load_config()
    raw = RawTripsExtractor().extract()["raw_trips"]
    month = cfg["pipeline"]["month"]
    
    stg = build_stg_trips(raw, month)
    daily = build_daily_trips(stg)
    payment = build_payment_stats(stg)
    zones = get_data_source(
        "csv", resolve(cfg["sources"]["zones"]["path"])
    ).get_df()
    top_zones = build_top_pickup_zones(stg, zones)
 
    get_loader("staging", stg).sink()
    get_loader("daily_trips", daily).sink()
    get_loader("payment_stats", payment).sink()
    get_loader("top_pickup_zones", top_zones).sink()

    print("Done: staging + 3 marts saved")


if __name__ == "__main__":
    main()
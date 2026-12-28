from src.config import load_config, resolve
from src.factory.loader_factory import get_sink_source


class AbstractLoader:
    def __init__(self, transformed_df):
        self.transformed_df = transformed_df

    def sink(self) -> None:
        raise ValueError("Not implemented")


class ConfigParquetLoader(AbstractLoader):
    key = ""   

    def sink(self) -> None:
        cfg = load_config()
        get_sink_source(
            sink_type="local",
            df=self.transformed_df,
            path=resolve(cfg["paths"][self.key]),   
            method="overwrite",
        ).load_df()

 
class StgTripsLoader(ConfigParquetLoader):
    key = "stg_trips"


class DailyTripsLoader(ConfigParquetLoader):
    key = "daily_trips"


class PaymentStatsLoader(ConfigParquetLoader):
    key = "payment_stats"


class TopPickupZonesLoader(ConfigParquetLoader):
    key = "top_pickup_zones"

 
_LOADERS = {
    "staging": StgTripsLoader,
    "daily_trips": DailyTripsLoader,
    "payment_stats": PaymentStatsLoader,
    "top_pickup_zones": TopPickupZonesLoader,
}


def get_loader(name: str, df) -> AbstractLoader:
    cls = _LOADERS.get(name)
    if cls is None:
        raise ValueError(f"Not implemented for loader: {name}")
    return cls(df)
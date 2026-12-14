from src.config import load_config, resolve
from src.factory.reader_factory import get_data_source


class Extractor:
    def extract(self) -> dict:
        raise ValueError("Not implemented")

class RawTripsExtractor(Extractor):
    def extract(self) -> dict:
        src = load_config()["sources"]["trips"]
        return {"raw_trips": get_data_source(src["type"], resolve(src["path"])).get_df()}


class MartInputsExtractor(Extractor):

    def extract(self) -> dict:
        cfg = load_config()
        zones = cfg["sources"]["zones"]
        return {
            "stg_trips": get_data_source("parquet", resolve(cfg["paths"]["stg_trips"])).get_df(),
            "zones": get_data_source(zones["type"], resolve(zones["path"])).get_df(),
        }
 
from src.config import load_config
from src.transforms.daily_trips import build_daily_trips
from src.transforms.stg_trips import build_stg_trips
class Transformer:
    def transform(self, inputDFs: dict):
        raise ValueError("Not implemented")

class DailyTripsTransformer(Transformer):
    def transform(self, inputDFs: dict):
        return build_daily_trips(inputDFs["stg_trips"])
class StgTripsTransformer(Transformer):
    def transform(self, inputDFs: dict):
        month = load_config()["pipeline"]["month"]
        return build_stg_trips(inputDFs["raw_trips"], month)

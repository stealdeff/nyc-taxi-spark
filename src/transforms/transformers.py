 
from src.config import load_config
from src.transforms.daily_trips import build_daily_trips
from src.transforms.stg_trips import build_stg_trips
from src.transforms.payment_stats import build_payment_stats
from src.transforms.top_pickup_zones import build_top_pickup_zones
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
class PaymentStatsTransformer(Transformer):
    def transform(self, inputDFs: dict):
        return build_payment_stats(inputDFs["stg_trips"])

class TopPickupZonesTransformer(Transformer):
    def transform(self, inputDFs: dict):
        return build_top_pickup_zones(inputDFs["stg_trips"],inputDFs["zones"])
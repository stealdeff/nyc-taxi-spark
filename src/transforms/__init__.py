from src.transforms.transformers import (
    DailyTripsTransformer,
    Transformer,
    StgTripsTransformer,
    PaymentStatsTransformer,
    TopPickupZonesTransformer
)

_TRANSFORMERS = {
    "staging": StgTripsTransformer,
    "daily_trips": DailyTripsTransformer,
    "payment_stats": PaymentStatsTransformer,
    "top_pickup_zones": TopPickupZonesTransformer
}


def get_transformer(name: str) -> Transformer:
    cls = _TRANSFORMERS.get(name)
    if cls is None:
        raise ValueError(f"Not implemented for transform: {name}")
    return cls()
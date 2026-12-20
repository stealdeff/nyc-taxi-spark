from src.transforms.transformers import (
    DailyTripsTransformer,
    Transformer,
    StgTripsTransformer
)

_TRANSFORMERS = {
    "staging": StgTripsTransformer,
    "daily_trips": DailyTripsTransformer,
 
}


def get_transformer(name: str) -> Transformer:
    cls = _TRANSFORMERS.get(name)
    if cls is None:
        raise ValueError(f"Not implemented for transform: {name}")
    return cls()
from src.factory.extractor import RawTripsExtractor,MartInputsExtractor
from src.loaders import get_loader
from src.transforms import get_transformer
_EXTRACTORS = {
    "staging": RawTripsExtractor,
    "daily_trips": MartInputsExtractor,
    "payment_stats": MartInputsExtractor,
    "top_pickup_zones": MartInputsExtractor,
}
class WorkFlow:
     def __init__(self, name: str):
        self.name = name
     def run(self) -> None:
        extractor_cls = _EXTRACTORS.get(self.name)
        if extractor_cls is None:
            raise ValueError(f"Unknown workflow: {self.name}")

        print(f"=== Start: {self.name} ===")
        input_dfs = extractor_cls().extract()                          
        transformed_df = get_transformer(self.name).transform(input_dfs)  
        get_loader(self.name, transformed_df).sink()                     
        print(f"=== Done: {self.name} ===")   
class WorkFlowRunner:
    
    def __init__(self, names: list[str]):
        self.names = names

    def run(self) -> None:
        for name in self.names:
            WorkFlow(name).run()
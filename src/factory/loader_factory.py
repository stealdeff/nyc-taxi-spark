 
from __future__ import annotations

from pyspark.sql import DataFrame


class DataSink:
    def __init__(
        self,
        df: DataFrame,
        path: str,
        method: str = "overwrite",
        params: dict | None = None,
    ) -> None:
        self.df = df
        self.path = path
        self.method = method
        self.params = params or {}

    def load_df(self) -> None:
        raise ValueError("Not implemented")


class LoadToLocalParquet(DataSink):
    def load_df(self) -> None:
        self.df.write.mode(self.method).parquet(self.path)

class LoadToLocalParquetWithPartition(DataSink):

    def load_df(self) -> None:
        columns = self.params.get("partitionByColumns", [])
        (
            self.df.write.mode(self.method)
            .option("overwriteSchema", "true")
            .partitionBy(*columns)
            .parquet(self.path)
        )

class LoadToDeltaTable(DataSink):
    def load_df(self) -> None:
        (
            self.df.write.format("delta").mode(self.method)
            .option("overwriteSchema", "true")
            .saveAsTable(self.path)
        )


_SINKS = {
    "local": LoadToLocalParquet,
    "local_with_partition": LoadToLocalParquetWithPartition,
    "delta": LoadToDeltaTable,
}


def get_sink_source(
    sink_type: str,
    df: DataFrame,
    path: str,
    method: str = "overwrite",
    params: dict | None = None,
) -> DataSink:
    sink = _SINKS.get(sink_type)
    if sink is None:
        raise ValueError(f"Not implemented for sink type: {sink_type}")
    return sink(df, path, method, params)
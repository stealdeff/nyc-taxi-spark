
from __future__ import annotations

from pyspark.sql import DataFrame, SparkSession

from src.spark import get_spark


class DataSource:
    def __init__(self, path: str, spark: SparkSession | None = None) -> None:
        self.path = path
        self.spark = spark or get_spark()

    def get_df(self) -> DataFrame:
        raise ValueError("Not implemented")


class CSVDataSource(DataSource):
    def get_df(self) -> DataFrame:
        return self.spark.read.csv(self.path, header=True, inferSchema=True)


class ParquetDataSource(DataSource):
    def get_df(self) -> DataFrame:
        return self.spark.read.parquet(self.path)


class DeltaDataSource(DataSource):
    def get_df(self) -> DataFrame:
        return self.spark.read.table(self.path)


_READERS = {
    "csv": CSVDataSource,
    "parquet": ParquetDataSource,
    "delta": DeltaDataSource,
}


def get_data_source(data_type: str, file_path: str, spark: SparkSession | None = None) -> DataSource:
    reader = _READERS.get(data_type)
    if reader is None:
        raise ValueError(f"Not implemented for data_type: {data_type}")
    return reader(file_path, spark)
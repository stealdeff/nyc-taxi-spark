import os

from pyspark.sql import SparkSession
def get_spark(app_name: str = "nyc-taxi-spark", master: str = "local[2]") -> SparkSession:
    """Одна сессия на весь запуск: local[2] чтобы не забить ноутбук, 8 партиций для shuffle."""
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master(master)
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.sql.session.timeZone", "America/New_York")
        .config("spark.driver.memory", "3g")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    if not os.environ.get("JAVA_HOME"):
        print("ВНИМАНИЕ: JAVA_HOME не задан, Spark может не стартовать (нужен JDK 17+)")

    return spark
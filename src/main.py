 
import os
os.environ.setdefault("JAVA_HOME", r"C:\Program Files\Microsoft\jdk-17.0.21.103-hotspot")
from src.config import load_config
from src.spark import get_spark
from src.workflows import WorkFlowRunner
def main() -> None:
    cfg = load_config()
    spark = get_spark(cfg["spark"]["app_name"], cfg["spark"]["master"])
    try:
        WorkFlowRunner(cfg["pipeline"]["workflows"]).run()
    finally:
        spark.stop()  


if __name__ == "__main__":
    main()
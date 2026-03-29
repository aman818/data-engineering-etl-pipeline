from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data
from utils.logger import logger

def run_pipeline():
    try:
        logger.info("Pipeline started")

        df = extract_data()
        df = transform_data(df)
        load_data(df)

        logger.info("Pipeline completed successfully")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()
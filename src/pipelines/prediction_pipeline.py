import pandas as pd
import joblib
from src.config import *
from src.components.data_transformation import new_data_transformation
import logging

def single_prediction(data):

    logging.info("Prediction Pipeline Started... ")

    try:
    
        df = pd.DataFrame([data])

        transformed_df = new_data_transformation(df)

        model = joblib.load(BEST_MODEL_PATH)
        prediction = model.predict(transformed_df)

        logging.info("Prediction Pipeline Finished...")

        return prediction[0]

    except Exception as e:
        logging.exception("Prediction Pipeline Failed: %s", e)
        return None



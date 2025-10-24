import pandas as pd
from src.config import *
import logging

logging.basicConfig(
    filename="logs/log_file.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def read_data():
    
    df = pd.read_csv(RAW_DATA_PATH)
    return df

def validate_data(df):
    required_cols = NUMERIC_FEATURES + CATEGORICAL_FEATURES + TARGET
    missing_cols = set(required_cols) - set(df.columns)

    if missing_cols:
        raise ValueError("Required columns are missing")
    
    else:
        return df[required_cols]
    
def validate_numeric_columns(df):
    for col in NUMERIC_FEATURES:
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise ValueError("Type of numeric columns are wrong")
    
    
    return df
    
def validate_categorical_columns(df):
    if 'cut' in df.columns:
        invalid_cuts = set(df['cut'].unique()) - set(CUT_ENCODING.keys())
        if invalid_cuts:
            raise ValueError(f"Invalid cut values: {invalid_cuts}. Valid: {list(CUT_ENCODING.keys())}")
    
    if 'color' in df.columns:
        invalid_colors = set(df['color'].unique()) - set(COLOR_ENCODING.keys())
        if invalid_colors:
            raise ValueError(f"Invalid color values: {invalid_colors}. Valid: {list(COLOR_ENCODING.keys())}")
    
    if 'clarity' in df.columns:
        invalid_clarity = set(df['clarity'].unique()) - set(CLARITY_ENCODING.keys())
        if invalid_clarity:
            raise ValueError(f"Invalid clarity values: {invalid_clarity}. Valid: {list(CLARITY_ENCODING.keys())}")
    

    return df

def remove_invalid_rows(df):
    
    df = df[
        (df['x'] > 0) &
        (df['y'] > 0) &
        (df['z'] > 0) &
        (df['carat'] > 0) &
        (df['depth'] >= 50) & (df['depth'] <= 75) &
        (df['table'] >= 50) & (df['table'] <= 80) &
        (df['price'] >= 0)

    ]

    return df

def data_ingestion():

    logging.info("Data Ingestion Started...")
    try:
        
        df = read_data()
        df = validate_data(df)
        df = validate_numeric_columns(df)
        df = validate_categorical_columns(df)
        df = remove_invalid_rows(df)

        logging.info("Data Ingestion Finished Successfully...")

        return df
    
    except Exception as e:
        logging.exception("Data ingestion Failed: %s", e)
        return None
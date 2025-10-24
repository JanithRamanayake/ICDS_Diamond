import pandas as pd
from src.config import *
from sklearn.impute import KNNImputer, SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
import joblib
import logging



def split_data(df):
    train_set, test_set = train_test_split(df, test_size=TEST_SIZE,random_state=RANDOM_STATE)

    return train_set, test_set


def train_data_preprocessing(train_df):

    num_imputer = KNNImputer(n_neighbors=KNN_N_NEIGHBORS, weights=KNN_WEIGHTS)
    train_df[NUMERIC_FEATURES] = num_imputer.fit_transform(train_df[NUMERIC_FEATURES])

    cat_imputer = SimpleImputer(strategy='most_frequent')
    train_df[CATEGORICAL_FEATURES] = cat_imputer.fit_transform(train_df[CATEGORICAL_FEATURES])

    encoding_maps = {
            'cut': CUT_ENCODING,
            'color': COLOR_ENCODING,
            'clarity': CLARITY_ENCODING
        }
    
    for col, mapping in encoding_maps.items():
        if col in train_df.columns:
            train_df[col] = train_df[col].map(mapping)

    iso = IsolationForest(contamination=IFOREST_CONTAMINATION, random_state=RANDOM_STATE)
    outlier_pred = iso.fit_predict(train_df[NUMERIC_FEATURES])
    train_df = train_df[outlier_pred == 1].reset_index(drop=True)

    scaler = StandardScaler()
    train_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES] = scaler.fit_transform(train_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES])

    
    preprocessing_objects = {
        "num_imputer": num_imputer,
        "cat_imputer": cat_imputer,
        "encoding_maps": encoding_maps,
        "outlier_detector": iso,
        "scaler":scaler
    }

    os.makedirs(os.path.dirname(ARTIFCAT_DIR), exist_ok=True)

    joblib.dump(preprocessing_objects, PREPROCESSING_ARTIFACT_PATH)

    return train_df


def test_data_preprocessing(test_df):

    preprocessing_objects = joblib.load(PREPROCESSING_ARTIFACT_PATH)

    num_imputer = preprocessing_objects["num_imputer"]
    cat_imputer = preprocessing_objects["cat_imputer"]
    encoding_maps = preprocessing_objects["encoding_maps"]
    outlier_detector = preprocessing_objects["outlier_detector"]
    scaler = preprocessing_objects["scaler"]

    test_df[NUMERIC_FEATURES] = num_imputer.transform(test_df[NUMERIC_FEATURES])
    test_df[CATEGORICAL_FEATURES] = cat_imputer.transform(test_df[CATEGORICAL_FEATURES])
    for col, mapping in encoding_maps.items():
        if col in test_df.columns:
            test_df[col] = test_df[col].map(mapping)

    test_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES] = scaler.fit_transform(test_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES])


    return test_df


def engineer_features(df):

    df['volume'] = df['x'] * df['y'] * df['z']
    df['carat_squared'] = df['carat'] ** 2
    df['carat_cubed'] = df['carat'] ** 3
    df['depth_to_table_ratio'] = df['depth'] / df['table'].replace(0, 0.001)

    return df

def model_training_data_transformation(df):

    logging.info("Data Transformation Started...")

    try:

        train_df, test_df = split_data(df)

        train_df = train_data_preprocessing(train_df)
        test_df = test_data_preprocessing(test_df)

        train_df = engineer_features(train_df)
        test_df = engineer_features(test_df)

        logging.info("Data Transformation Finished...")

        return train_df, test_df
    except Exception as e:
        logging.exception("Data Transformation Failed: %s", e)
        return None


def new_data_transformation(df):

    logging.info("Data Transformation Started...")

    try :
        df = test_data_preprocessing(df)
        df = engineer_features(df)

        logging.info("Data Transformation Finished...")

        return df
    except Exception as e:
        logging.exception("Data Transformation Failed: %s", e)
        return None
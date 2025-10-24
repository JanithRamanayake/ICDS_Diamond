import pandas as pd
from src.config import *
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV, RandomizedSearchCV
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os
import logging

def train_model(train_set):

    logging.info("Model Training Started...")

    try:

        X_train = train_set.drop('price', axis=1).to_numpy()
        
        y_train = train_set["price"].to_numpy()
        
        param_grid = {
        'n_estimators': [100],
        'max_depth': [10],
        'min_samples_split': [2],
        'min_samples_leaf': [1],
        'max_features': ['sqrt']
    }
        
        rf = RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1)
        
        grid_search = GridSearchCV(
            estimator=rf,
            param_grid=param_grid,
            cv=3,
            scoring='neg_mean_absolute_error',
            n_jobs=-1,
            verbose=1
        )
        
        grid_search.fit(X_train, y_train)

        best_params = grid_search.best_params_

        best_model = grid_search.best_estimator_


        os.makedirs(os.path.dirname(MODEL_DIR), exist_ok=True)
        MODEL_PATH = os.path.join(MODEL_DIR, MODEL_VERSION)

        joblib.dump(best_model, MODEL_PATH)

        logging.info("Model Training Finished...")
        logging.info(f"Model Parameters \n {best_params}")

        return best_model
    except Exception as e:
        logging.exception("Model Training Failed: %s", e)
        return None




def evaluate_model(model, test_set):

    logging.info("Model Evaluation Started...")

    try:
    
        X_test = test_set.drop('price',axis = 1).to_numpy()
        y_test = test_set["price"].to_numpy()
        
        predictions = model.predict(X_test)
        
        mae = mean_absolute_error(y_test, predictions)
        rmse = np.sqrt(mean_squared_error(y_test, predictions))
        r2 = r2_score(y_test, predictions)
        mape = np.mean(np.abs((y_test - predictions) / y_test)) * 100
        
        metrics = {
            'MAE': mae,
            'RMSE': rmse,
            'R2': r2,
            'MAPE': mape
        }

        logging.info("Model Evaluation Finished...")

        return metrics, predictions
    except Exception as e:
        logging.exception("Model Evaluation Failed: %s", e)
        return None
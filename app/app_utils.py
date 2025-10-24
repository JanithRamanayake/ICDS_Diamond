import os
import sys
import streamlit as st
import pandas as pd
import joblib
from src.config import *


@st.cache_data
def load_data():
    try:
        df = pd.read_csv(RAW_DATA_PATH)
        return df
    except FileNotFoundError:
        st.error(f"Data file not found at {RAW_DATA_PATH}")
        st.stop()
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()

@st.cache_resource
def load_model():
    
    try:
                
        model = joblib.load(BEST_MODEL_PATH)
        preprocessing_objects  = joblib.load(PREPROCESSING_ARTIFACT_PATH)

        return model, preprocessing_objects 
    
    except FileNotFoundError as e:
        st.error(f"Model files not found. Please train the model first. Error: {e}")
        st.stop()
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.stop()

def get_feature_explanation(feature):
    
    explanations = {
        'carat': 'Weight of the diamond. Larger diamonds are rarer and more expensive.',
        'cut': 'Quality of the cut. Affects how well the diamond reflects light.',
        'color': 'Diamond color grade. D (colorless) is best, J has noticeable color.',
        'clarity': 'How clear the diamond is. IF (Internally Flawless) is best.',
        'depth': 'Total depth percentage = z / mean(x, y). Affects brilliance.',
        'table': 'Width of top of diamond relative to widest point.',
        'x': 'Length in mm',
        'y': 'Width in mm',
        'z': 'Depth in mm'
    }
    
    return explanations.get(feature, 'No explanation available.')

def format_price(price):
    
    return f"${price:,.2f}"

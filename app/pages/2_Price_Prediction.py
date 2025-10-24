import streamlit as st
import os
import sys
import math
import pandas as pd
import numpy as np
import plotly.express as px
from app.app_utils import load_model, get_feature_explanation, format_price
from src.pipelines.prediction_pipeline import single_prediction

st.set_page_config(page_title="Price Prediction", page_icon="🔮", layout="wide")

st.title("🔮 Diamond Price Prediction")
st.markdown("Enter diamond characteristics to get an instant price prediction.")

try:
    model, preprocessing_objects = load_model()
    
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

col1, col2 = st.columns([2, 1])

with col1:
    st.header("Diamond Characteristics")

    with st.form("prediction_form"):
        
        # Carat
        st.subheader("1️⃣ Carat (Weight)")
        carat = st.slider(
            "Carat",
            min_value=0.2,
            max_value=5.0,
            value=1.0,
            step=0.01,
            help=get_feature_explanation('carat')
        )
        
        st.markdown("---")
        
        # Categorical features
        st.subheader("2️⃣ Quality Characteristics (4Cs)")
        
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            cut = st.selectbox(
                "Cut",
                options=['Fair', 'Good', 'Very Good', 'Premium', 'Ideal'],
                index=4,  # Default to Ideal
                help=get_feature_explanation('cut')
            )
        
        with col_b:
            color = st.selectbox(
                "Color",
                options=['D', 'E', 'F', 'G', 'H', 'I', 'J'],
                index=2,  # Default to F
                help=get_feature_explanation('color')
            )
        
        with col_c:
            clarity = st.selectbox(
                "Clarity",
                options=['IF', 'VVS1', 'VVS2', 'VS1', 'VS2', 'SI1', 'SI2', 'I1'],
                index=3,  # Default to VS1
                help=get_feature_explanation('clarity')
            )
        
        st.markdown("---")
        
        # Proportions
        st.subheader("3️⃣ Proportions")
        
        col_d, col_e = st.columns(2)
        
        with col_d:
            depth = st.slider(
                "Depth %",
                min_value=50.0,
                max_value=75.0,
                value=61.5,
                step=0.1,
                help=get_feature_explanation('depth')
            )
        
        with col_e:
            table = st.slider(
                "Table %",
                min_value=50.0,
                max_value=80.0,
                value=57.0,
                step=0.1,
                help=get_feature_explanation('table')
            )
        
        st.markdown("---")
        
        # Dimensions
        st.subheader("4️⃣ Physical Dimensions (mm)")
        
        col_f, col_g, col_h = st.columns(3)
        
        with col_f:
            x = st.number_input(
                "Length (x)",
                min_value=0.0,
                max_value=15.0,
                value=6.5,
                step=0.01,
                help=get_feature_explanation('x')
            )
        
        with col_g:
            y = st.number_input(
                "Width (y)",
                min_value=0.0,
                max_value=15.0,
                value=6.5,
                step=0.01,
                help=get_feature_explanation('y')
            )
        
        with col_h:
            z = st.number_input(
                "Depth (z)",
                min_value=0.0,
                max_value=10.0,
                value=4.0,
                step=0.01,
                help=get_feature_explanation('z')
            )
        
        st.markdown("---")
        
        # Submit button
        submit_button = st.form_submit_button(
            label="🔮 Predict Price",
            use_container_width=True
        )

with col2:
    st.header("Prediction Result")
    
    # Placeholder for result
    result_placeholder = st.empty()
    
    if submit_button:
        # Validate inputs
        if x <= 0 or y <= 0 or z <= 0:
            st.error("❌ Dimensions must be greater than 0!")
        elif carat <= 0:
            st.error("❌ Carat must be greater than 0!")
        else:
            try:
                # Create input dictionary
                diamond_data = {
                    'carat': carat,
                    'cut': cut,
                    'color': color,
                    'clarity': clarity,
                    'depth': depth,
                    'table': table,
                    'x': x,
                    'y': y,
                    'z': z
                }
                
                # Show spinner while processing
                with st.spinner("Processing..."):
                                    
                    # Make prediction
                    prediction = single_prediction(diamond_data)
                
                # Display result with styling
                result_placeholder.markdown(f"""
                    <div style='padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                border-radius: 15px; text-align: center; color: white; box-shadow: 0 10px 30px rgba(0,0,0,0.3);'>
                        <h2 style='margin: 0; font-size: 1.2rem; font-weight: normal;'>Predicted Price</h2>
                        <h1 style='margin: 1rem 0; font-size: 3.5rem; font-weight: bold;'>{format_price(prediction)}</h1>
                        <p style='margin: 0; font-size: 0.9rem; opacity: 0.9;'>Estimated market value</p>
                    </div>
                """, unsafe_allow_html=True)
                
                
                st.markdown("---")
                
                # Additional information
                st.subheader("💡 Confidence Range")
                
                # Price range estimate (assuming ~10% variance)
                lower_bound = prediction * 0.90
                upper_bound = prediction * 1.10
                
                st.info(f"""
                {format_price(lower_bound)} - {format_price(upper_bound)}
                
                """)
                
                # Show input summary
                st.subheader("📋 Input Summary")
                
                input_df = pd.DataFrame([diamond_data])
                st.dataframe(input_df, use_container_width=True)
                
                
            except Exception as e:
                st.error(f"❌ Error making prediction: {e}")
                st.exception(e)
    else:
        result_placeholder.info("👈 Fill in the diamond characteristics and click 'Predict Price' to get an estimate.")
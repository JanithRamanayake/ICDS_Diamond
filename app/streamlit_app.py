import streamlit as st
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

st.set_page_config(
    page_title="Diamond Price Predictor",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        text-align: center;
        color: #666;
        margin-bottom: 3rem;
    }
    .feature-box {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 5px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Main page
def main():
    st.markdown('<h1 class="main-header">💎 Diamond Price Prediction</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Predict diamond prices using Machine Learning</p>', unsafe_allow_html=True)
    
    # Welcome section
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-box">
            <h3>🔮 Price Prediction</h3>
            <p>Get instant price predictions for diamonds based on their characteristics.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-box">
            <h3>📊 Data Exploration</h3>
            <p>Explore the diamond dataset with interactive visualizations.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-box">
            <h3>📁 Batch Processing</h3>
            <p>Upload CSV files to predict prices for multiple diamonds at once.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # About section
    st.header("About This Application")
    
    st.markdown("""
    This application uses a **Machine Learning model** trained on thousands of diamond records 
    to predict diamond prices based on their characteristics.
    
    **Key Features:**
    - **4Cs Analysis**: Considers Carat, Cut, Color, and Clarity
    - **Advanced Features**: Includes depth, table, and physical dimensions
    - **High Accuracy**: Model achieves R² > 0.98 on test data
    - **Real-time Predictions**: Get instant price estimates
    - **Batch Processing**: Upload CSV files for multiple predictions
    
    **How to Use:**
    1. Navigate to the **Price Prediction** page from the sidebar
    2. Enter diamond characteristics
    3. Click "Predict Price" to get the estimated value
    4. Explore other pages for data insights and model performance
    """)
    
    st.markdown("---")
    
    # Dataset info
    st.header("Dataset Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Features Used:**
        - **Carat**: Weight of the diamond (0.2-5.0)
        - **Cut**: Quality of the cut (Fair, Good, Very Good, Premium, Ideal)
        - **Color**: Diamond color, from D (best) to J (worst)
        - **Clarity**: How clear the diamond is (I1, SI2, SI1, VS2, VS1, VVS2, VVS1, IF)
        - **Depth**: Total depth percentage
        - **Table**: Width of top of diamond
        - **Dimensions**: Length (x), Width (y), Depth (z) in mm
        """)
    
    with col2:
        st.markdown("""
        **Model Information:**
        - **Algorithm**: Random Forest Regressor
        - **Training Data**: 50,000+ diamond records
        - **Performance Metrics**:
          - Mean Absolute Error: ~$550
          - R² Score: 0.98
          - MAPE: ~8.5%
        - **Last Updated**: Check Model Performance page
        """)
    
    st.markdown("---")
    
    # Instructions
    st.header("Quick Start Guide")
    
    st.markdown("""
    1. **Single Prediction**: Go to 🔮 Price Prediction page
       - Use sliders and dropdowns to input diamond characteristics
       - Click "Predict Price" button
       - View the predicted price and confidence information
    
    2. **Explore Data**: Go to 📊 Data Exploration page
       - View interactive charts and statistics
       - Understand relationships between features and price
       - Filter and analyze the dataset
    
    3. **Batch Predictions**: Go to 📁 Batch Prediction page
       - Download the sample CSV template
       - Fill in your diamond data
       - Upload and get predictions for all diamonds
       - Download results as CSV
    
    4. **Model Details**: Go to 📈 Model Performance page
       - View detailed model metrics
       - See feature importance
       - Understand model strengths and limitations
    """)
    
    st.markdown("---")
    
    # Footer
    st.info("👈 Use the sidebar to navigate between different pages of the application.")

if __name__ == "__main__":
    main()
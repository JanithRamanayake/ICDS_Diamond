import streamlit as st
import os
import sys
from app.app_utils import load_data
import math
import plotly.express as px

st.set_page_config(page_title="Data Exploration", page_icon="📊", layout="wide")

df = load_data()

st.title("📊 Data Exploration")
st.markdown("Explore the diamond dataset with interactive visualizations.")

st.sidebar.header("Filters")


min_price = 0
max_price_raw = df['price'].max()
max_price = math.ceil(max_price_raw / 1000) * 1000

price_range = st.sidebar.slider(
    "Price Range ($)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

min_carat = 0.0
max_carat = float(df['carat'].max())
carat_range = st.sidebar.slider(
    "Carat Range",
    min_value=min_carat,
    max_value=max_carat,
    value=(min_carat, max_carat)
)

all_cuts = df['cut'].unique().tolist()
selected_cuts = st.sidebar.multiselect(
    "Cut",
    options=all_cuts,
    default=all_cuts
)


if not selected_cuts:
    selected_cuts = all_cuts

df_filtered = df[
    (df['price'] >= price_range[0]) &
    (df['price'] <= price_range[1]) &
    (df['carat'] >= carat_range[0]) &
    (df['carat'] <= carat_range[1]) &
    (df['cut'].isin(selected_cuts))
]

tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "💎 Distributions", "🔗 Relationships", "📊 Statistics"])

with tab1:
    st.header("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Diamonds", f"{len(df_filtered):,}")

    with col2:
        avg_price = df_filtered['price'].mean()
        st.metric("Average Price", f"${avg_price:,.0f}")

    with col3:
        avg_carat = df_filtered['carat'].mean()
        st.metric("Average Carat", f"{avg_carat:.2f}")
    
    st.markdown("---")

    st.subheader("Sample Data")
    st.dataframe(df_filtered.head(100), use_container_width=True, hide_index=True)

    csv = df_filtered.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",\
        data=csv,
        file_name="filtered_diamonds.csv",
        mime="text/csv"
    )

with tab2:
    st.header("Feature Distributions")

    col1, col2 = st.columns(2)

    with col1:
        
        fig = px.histogram(
            df_filtered,
            x='price',
            nbins=50,
            title='Price Distribution',
            labels={'price': 'Price ($)', 'count': 'Frequency'},
            color_discrete_sequence=['#d24e01'] 
            
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        
        fig = px.histogram(
            df_filtered,
            x='carat',
            nbins=50,
            title='Carat Distribution',
            labels={'carat': 'Carat', 'count': 'Frequency'},
            color_discrete_sequence=['#d24e01']
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        
        cut_counts = df_filtered['cut'].value_counts()
        fig = px.bar(
            x=cut_counts.index,
            y=cut_counts.values,
            title='Cut Distribution',
            labels={'x': 'Cut', 'y': 'Count'},
            color_discrete_sequence=['#d24e01']
        )
        st.plotly_chart(fig, use_container_width=True)
        
        
        color_counts = df_filtered['color'].value_counts().sort_index()
        fig = px.bar(
            x=color_counts.index,
            y=color_counts.values,
            title='Color Distribution',
            labels={'x': 'Color', 'y': 'Count'},
            color_discrete_sequence=['#d24e01']
        )
        st.plotly_chart(fig, use_container_width=True)
    
with tab3:
    st.header("Feature Relationships")

    fig = px.scatter(
        df_filtered.sample(min(5000, len(df_filtered))),
        x='carat',
        y='price',
        color='cut',
        title='Price vs Carat (colored by Cut)',
        labels={'carat': 'Carat', 'price': 'Price ($)'},
        opacity=0.6
    )
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        fig = px.box(
            df_filtered,
            x='cut',
            y='price',
            title='Price by Cut',
            labels={'cut': 'Cut', 'price': 'Price ($)'},
            color_discrete_sequence=['#d24e01']

        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.box(
            df_filtered,
            x='color',
            y='price',
            title='Price by Color',
            labels={'color': 'Color', 'price': 'Price ($)'},
            color_discrete_sequence=['#d24e01']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Correlation Matrix")
    numeric_cols = ['carat', 'depth', 'table', 'price', 'x', 'y', 'z']
    corr_matrix = df_filtered[numeric_cols].corr()
    
    fig = px.imshow(
        corr_matrix,
        text_auto='.2f',
        title='Feature Correlation Heatmap',
        color_continuous_scale='Oranges',
        aspect='auto'
    )
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.header("Detailed Statistics")

    st.subheader("Summary Statistics")
    st.dataframe(df_filtered.describe(), use_container_width=True)

    st.markdown("---")

    st.subheader("Price Statistics by Cut")
    price_by_cut = df_filtered.groupby('cut')['price'].agg([
        ('Count', 'count'),
        ('Mean', 'mean'),
        ('Median', 'median'),
        ('Std', 'std'),
        ('Min', 'min'),
        ('Max', 'max')
    ]).round(2)
    st.dataframe(price_by_cut, use_container_width=True)

    st.markdown("---")
    
    st.subheader("Price Statistics by Color")
    price_by_color = df_filtered.groupby('color')['price'].agg([
        ('Count', 'count'),
        ('Mean', 'mean'),
        ('Median', 'median'),
        ('Std', 'std'),
        ('Min', 'min'),
        ('Max', 'max')
    ]).round(2)
    st.dataframe(price_by_color, use_container_width=True)
    
    st.markdown("---")

    st.subheader("Price Statistics by Clarity")
    price_by_clarity = df_filtered.groupby('clarity')['price'].agg([
        ('Count', 'count'),
        ('Mean', 'mean'),
        ('Median', 'median'),
        ('Std', 'std'),
        ('Min', 'min'),
        ('Max', 'max')
    ]).round(2)
    st.dataframe(price_by_clarity, use_container_width=True)







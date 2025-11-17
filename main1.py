import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import re
from typing import Dict, List, Tuple
import base64
from io import BytesIO
import numpy as np

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PAGE CONFIGURATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.set_page_config(
    page_title="IK Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# CUSTOM CSS STYLING
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #E8F0FE 0%, #ffffff 100%);
        position: relative;
        overflow: hidden;
    }
    
    .main::before {
        content: '';
        position: fixed;
        width: 200%;
        height: 200%;
        top: -50%;
        left: -50%;
        z-index: -1;
        background: 
            radial-gradient(circle at 20% 50%, rgba(26, 115, 232, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(102, 126, 234, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 40% 20%, rgba(118, 75, 162, 0.08) 0%, transparent 50%);
        animation: backgroundMove 20s ease-in-out infinite;
    }
    
    @keyframes backgroundMove {
        0%, 100% { transform: translate(0, 0) rotate(0deg); }
        33% { transform: translate(5%, 5%) rotate(3deg); }
        66% { transform: translate(-5%, 5%) rotate(-3deg); }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.1); }
    }
    
    @keyframes wiggle {
        0%, 100% { transform: rotate(0deg); }
        25% { transform: rotate(15deg); }
        75% { transform: rotate(-15deg); }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 6px 20px rgba(26, 115, 232, 0.3); }
        50% { box-shadow: 0 6px 30px rgba(26, 115, 232, 0.6), 0 0 40px rgba(26, 115, 232, 0.3); }
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes bounceIn {
        0% {
            opacity: 0;
            transform: scale(0.3);
        }
        50% {
            opacity: 1;
            transform: scale(1.05);
        }
        70% {
            transform: scale(0.9);
        }
        100% {
            transform: scale(1);
        }
    }
    
    .floating {
        animation: float 4s ease-in-out infinite;
    }
    
    .button-container {
        animation: bounceIn 1s ease;
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #1A73E8 0%, #1557b0 100%);
        color: white;
        border: none;
        padding: 25px 40px;
        font-size: 22px;
        font-weight: 600;
        border-radius: 16px;
        cursor: pointer;
        transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        box-shadow: 0 6px 20px rgba(26, 115, 232, 0.3);
        width: 100%;
        position: relative;
        overflow: hidden;
        animation: glow 3s ease-in-out infinite;
    }
    
    .stButton>button:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transition: left 0.6s;
    }
    
    .stButton>button:hover:before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-5px) scale(1.05);
        box-shadow: 0 15px 40px rgba(26, 115, 232, 0.6);
        background: linear-gradient(90deg, #1557b0 0%, #1A73E8 100%);
    }
    
    .stButton>button:active {
        transform: translateY(-2px) scale(1.02);
        transition: all 0.1s;
    }
    
    .emoji-large {
        font-size: 60px;
        display: inline-block;
        animation: wiggle 2s ease-in-out infinite;
    }
    
    .hero-title {
        font-size: 120px;
        font-weight: 700;
        color: #1A73E8;
        text-align: center;
        margin-bottom: 20px;
        animation: fadeInDown 1s ease;
        text-shadow: 2px 2px 4px rgba(26, 115, 232, 0.2);
    }
    
    .hero-tagline {
        font-size: 42px;
        color: #5f6368;
        text-align: center;
        margin-bottom: 30px;
        animation: fadeIn 1.5s ease;
        font-weight: 500;
    }
    
    .kpi-card {
        background: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    }
    
    .kpi-card:hover {
        transform: translateY(-8px) scale(1.05);
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
    }
    
    .kpi-value {
        font-size: 24px;
        font-weight: 700;
        margin: 8px 0;
    }
    
    .kpi-label {
        font-size: 12px;
        color: #5f6368;
        font-weight: 500;
    }
    
    .kpi-green {
        color: #0f9d58;
    }
    
    .kpi-red {
        color: #d93025;
    }
    
    .kpi-blue {
        color: #1A73E8;
    }
    
    .insight-box {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #1A73E8;
        margin: 8px 0;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
    }
    
    .insight-box:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    }
    
    .insight-box h3 {
        margin: 5px 0;
        font-size: 22px;
    }
    
    .insight-box h4 {
        margin: 5px 0;
        font-size: 16px;
        color: #202124;
    }
    
    .insight-box p {
        margin: 5px 0;
        font-size: 13px;
        color: #5f6368;
        line-height: 1.4;
    }
    
    .comparison-header {
        background: linear-gradient(90deg, #1A73E8 0%, #1557b0 100%);
        color: white;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 20px;
        text-align: center;
    }
    
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #1A73E8, transparent);
        margin: 25px 0;
    }
    
    .prediction-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 12px;
        margin: 10px 0;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    }
    
    .prediction-card:hover {
        transform: translateY(-8px) scale(1.03);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
    }
    
    .stExpander {
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    .stExpander:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    div[data-testid="stFileUploader"] {
        transition: all 0.3s ease;
    }
    
    div[data-testid="stFileUploader"]:hover {
        transform: scale(1.01);
    }
    
    .stDataFrame {
        animation: slideInRight 0.5s ease;
    }
    
    .floating-particles {
        position: fixed;
        width: 100%;
        height: 100%;
        top: 0;
        left: 0;
        pointer-events: none;
        z-index: -1;
    }
    
    .particle {
        position: absolute;
        background: radial-gradient(circle, rgba(26, 115, 232, 0.3) 0%, transparent 70%);
        border-radius: 50%;
        animation: floatParticle 15s infinite;
    }
    
    @keyframes floatParticle {
        0% {
            transform: translateY(100vh) translateX(0) scale(0);
            opacity: 0;
        }
        10% {
            opacity: 1;
        }
        90% {
            opacity: 1;
        }
        100% {
            transform: translateY(-100px) translateX(100px) scale(1);
            opacity: 0;
        }
    }
    
    .prediction-card h3 {
        margin: 5px 0;
        font-size: 20px;
    }
    
    .prediction-card h4 {
        margin: 5px 0;
        font-size: 16px;
        opacity: 0.95;
    }
    
    .prediction-card p {
        margin: 5px 0;
        font-size: 13px;
        opacity: 0.9;
    }
</style>
""", unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HELPER FUNCTIONS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def extract_employee_year(filename: str) -> Tuple[str, str]:
    """Extract employee name and year from filename"""
    filename = filename.replace('.xlsx', '').replace('.xls', '')
    parts = filename.split('_')
    if len(parts) >= 2:
        year = parts[-1]
        name = '_'.join(parts[:-1])
        return name.lower(), year
    return filename.lower(), "unknown"

@st.cache_data
def load_excel_file(file) -> pd.DataFrame:
    """Load and validate Excel file"""
    try:
        df = pd.read_excel(file)
        
        # Expected columns with flexible naming
        expected_base = ['Employee Name', 'Year', 'Month', 'Estimated Order', 
                        'Estimated Revenue', 'Actual Order', 'Actual Revenue']
        
        # Check if columns match (with or without 's' in Order/Orders)
        df.columns = df.columns.str.strip()
        
        # Normalize column names
        column_mapping = {}
        for col in df.columns:
            col_lower = col.lower()
            if 'estimated' in col_lower and 'order' in col_lower:
                column_mapping[col] = 'Estimated Order'
            elif 'estimated' in col_lower and 'revenue' in col_lower:
                column_mapping[col] = 'Estimated Revenue'
            elif 'actual' in col_lower and 'order' in col_lower:
                column_mapping[col] = 'Actual Order'
            elif 'actual' in col_lower and 'revenue' in col_lower:
                column_mapping[col] = 'Actual Revenue'
        
        df.rename(columns=column_mapping, inplace=True)
        
        # Validate required columns exist
        required_cols = ['Estimated Order', 'Estimated Revenue', 'Actual Order', 'Actual Revenue', 'Month']
        for col in required_cols:
            if col not in df.columns:
                st.warning(f"⚠️ File {file.name} is missing column: {col}. Skipping...")
                return None
        
        # Convert numeric columns to integers
        numeric_cols = ['Estimated Order', 'Estimated Revenue', 'Actual Order', 'Actual Revenue']
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        
        return df
    except Exception as e:
        st.error(f"❌ Error loading {file.name}: {str(e)}")
        return None

def calculate_kpis(df: pd.DataFrame) -> Dict:
    """Calculate KPIs from dataframe"""
    kpis = {
        'total_est_orders': int(df['Estimated Order'].sum()),
        'total_act_orders': int(df['Actual Order'].sum()),
        'total_est_revenue': int(df['Estimated Revenue'].sum()),
        'total_act_revenue': int(df['Actual Revenue'].sum()),
        'avg_est_orders': int(df['Estimated Order'].mean()),
        'avg_act_orders': int(df['Actual Order'].mean()),
        'avg_est_revenue': int(df['Estimated Revenue'].mean()),
        'avg_act_revenue': int(df['Actual Revenue'].mean()),
    }
    
    # Calculate accuracy
    if kpis['total_est_orders'] > 0:
        kpis['accuracy'] = round((kpis['total_act_orders'] / kpis['total_est_orders']) * 100, 2)
    else:
        kpis['accuracy'] = 0
    
    # Most profitable month
    max_rev_idx = df['Actual Revenue'].idxmax()
    kpis['best_month'] = df.loc[max_rev_idx, 'Month']
    kpis['best_month_revenue'] = int(df.loc[max_rev_idx, 'Actual Revenue'])
    
    # Worst month
    min_rev_idx = df['Actual Revenue'].idxmin()
    kpis['worst_month'] = df.loc[min_rev_idx, 'Month']
    kpis['worst_month_revenue'] = int(df.loc[min_rev_idx, 'Actual Revenue'])
    
    return kpis

def filter_by_timeframe(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    """Filter dataframe based on selected timeframe"""
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    
    if timeframe == "1 Year (12 Months)":
        return df
    elif timeframe == "6 Months":
        return df.tail(6)
    elif timeframe == "3 Months":
        return df.tail(3)
    elif timeframe == "1 Month":
        return df.tail(1)
    
    return df

def combine_years_data(df_2023: pd.DataFrame, df_2024: pd.DataFrame) -> pd.DataFrame:
    """Combine 2023 and 2024 data for 2-year analysis"""
    df_2023_copy = df_2023.copy()
    df_2024_copy = df_2024.copy()
    
    df_2023_copy['Year_Month'] = '2023-' + df_2023_copy['Month']
    df_2024_copy['Year_Month'] = '2024-' + df_2024_copy['Month']
    
    return pd.concat([df_2023_copy, df_2024_copy], ignore_index=True)

def calculate_insights(df: pd.DataFrame) -> Dict:
    """Calculate performance insights"""
    df = df.copy()
    df['accuracy_pct'] = (df['Actual Order'] / df['Estimated Order'].replace(0, 1)) * 100
    
    insights = {
        'underestimated': len(df[df['accuracy_pct'] >= 110]),
        'accurate': len(df[(df['accuracy_pct'] >= 90) & (df['accuracy_pct'] < 110)]),
        'overestimated': len(df[df['accuracy_pct'] < 90]),
        'avg_underestimation': df[df['accuracy_pct'] >= 110]['accuracy_pct'].mean() if len(df[df['accuracy_pct'] >= 110]) > 0 else 0,
        'avg_overestimation': df[df['accuracy_pct'] < 90]['accuracy_pct'].mean() if len(df[df['accuracy_pct'] < 90]) > 0 else 0,
        'consistency_score': 100 - df['accuracy_pct'].std() if df['accuracy_pct'].std() > 0 else 100
    }
    
    return insights

def predict_next_year(df_2023: pd.DataFrame, df_2024: pd.DataFrame) -> Dict:
    """Predict 2025 performance based on 2023 and 2024 data"""
    
    # Calculate growth rates
    revenue_2023 = df_2023['Actual Revenue'].sum()
    revenue_2024 = df_2024['Actual Revenue'].sum()
    orders_2023 = df_2023['Actual Order'].sum()
    orders_2024 = df_2024['Actual Order'].sum()
    
    revenue_growth_rate = ((revenue_2024 - revenue_2023) / revenue_2023) if revenue_2023 > 0 else 0
    orders_growth_rate = ((orders_2024 - orders_2023) / orders_2023) if orders_2023 > 0 else 0
    
    # Predict 2025
    predicted_revenue_2025 = int(revenue_2024 * (1 + revenue_growth_rate))
    predicted_orders_2025 = int(orders_2024 * (1 + orders_growth_rate))
    
    # Calculate trend
    if revenue_growth_rate > 0.15:
        trend = "Strong Upward 📈"
    elif revenue_growth_rate > 0:
        trend = "Moderate Growth 📊"
    elif revenue_growth_rate > -0.1:
        trend = "Stable ➡️"
    else:
        trend = "Declining 📉"
    
    # Accuracy trend
    acc_2023 = (orders_2023 / df_2023['Estimated Order'].sum() * 100) if df_2023['Estimated Order'].sum() > 0 else 0
    acc_2024 = (orders_2024 / df_2024['Estimated Order'].sum() * 100) if df_2024['Estimated Order'].sum() > 0 else 0
    acc_improvement = acc_2024 - acc_2023
    
    # Month-wise consistency
    df_2023['monthly_accuracy'] = (df_2023['Actual Order'] / df_2023['Estimated Order'].replace(0, 1)) * 100
    df_2024['monthly_accuracy'] = (df_2024['Actual Order'] / df_2024['Estimated Order'].replace(0, 1)) * 100
    
    consistency_2023 = df_2023['monthly_accuracy'].std()
    consistency_2024 = df_2024['monthly_accuracy'].std()
    consistency_improvement = consistency_2023 - consistency_2024
    
    prediction = {
        'predicted_revenue': predicted_revenue_2025,
        'predicted_orders': predicted_orders_2025,
        'revenue_growth_rate': round(revenue_growth_rate * 100, 2),
        'orders_growth_rate': round(orders_growth_rate * 100, 2),
        'trend': trend,
        'accuracy_improvement': round(acc_improvement, 2),
        'consistency_score': round(100 - consistency_2024, 2),
        'consistency_improvement': round(consistency_improvement, 2),
        'revenue_2023': int(revenue_2023),
        'revenue_2024': int(revenue_2024),
        'orders_2023': int(orders_2023),
        'orders_2024': int(orders_2024)
    }
    
    return prediction

def create_orders_chart(df: pd.DataFrame, title: str) -> go.Figure:
    """Create Estimated vs Actual Orders line chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['Month'], y=df['Estimated Order'],
        mode='lines+markers',
        name='Estimated Orders',
        line=dict(color='#FFA726', width=3),
        marker=dict(size=8)
    ))
    
    fig.add_trace(go.Scatter(
        x=df['Month'], y=df['Actual Order'],
        mode='lines+markers',
        name='Actual Orders',
        line=dict(color='#1A73E8', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title="Month",
        yaxis_title="Orders",
        hovermode='x unified',
        template='plotly_white',
        height=350,
        font=dict(size=11)
    )
    
    return fig

def create_revenue_chart(df: pd.DataFrame, title: str) -> go.Figure:
    """Create Estimated vs Actual Revenue bar chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df['Month'], y=df['Estimated Revenue'],
        name='Estimated Revenue',
        marker_color='#FFA726'
    ))
    
    fig.add_trace(go.Bar(
        x=df['Month'], y=df['Actual Revenue'],
        name='Actual Revenue',
        marker_color='#1A73E8'
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title="Month",
        yaxis_title="Revenue",
        barmode='group',
        hovermode='x unified',
        template='plotly_white',
        height=350,
        font=dict(size=11)
    )
    
    return fig

def create_accuracy_chart(df: pd.DataFrame, title: str) -> go.Figure:
    """Create monthly accuracy trend chart"""
    df = df.copy()
    df['accuracy_pct'] = (df['Actual Order'] / df['Estimated Order'].replace(0, 1)) * 100
    
    colors = ['#0f9d58' if x >= 110 else '#FFA726' if x >= 90 else '#d93025' for x in df['accuracy_pct']]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df['Month'], y=df['accuracy_pct'],
        marker_color=colors,
        name='Accuracy %'
    ))
    
    fig.add_hline(y=110, line_dash="dash", line_color="green", annotation_text="110%")
    fig.add_hline(y=90, line_dash="dash", line_color="red", annotation_text="90%")
    
    fig.update_layout(
        title=title,
        xaxis_title="Month",
        yaxis_title="Accuracy %",
        hovermode='x unified',
        template='plotly_white',
        height=350,
        font=dict(size=11)
    )
    
    return fig

def display_kpi_card(label: str, value: str, color_class: str = "kpi-blue"):
    """Display a KPI card"""
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value {color_class}">{value}</div>
    </div>
    """, unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SESSION STATE INITIALIZATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if 'page' not in st.session_state:
    st.session_state.page = 'home'

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HOME PAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def home_page():
    st.markdown('<div style="height: 50px;"></div>', unsafe_allow_html=True)
    
    # Floating particles background
    st.markdown("""
    <div class="floating-particles">
        <div class="particle" style="width: 80px; height: 80px; top: 10%; left: 10%; animation-delay: 0s;"></div>
        <div class="particle" style="width: 60px; height: 60px; top: 20%; left: 80%; animation-delay: 2s;"></div>
        <div class="particle" style="width: 100px; height: 100px; top: 60%; left: 15%; animation-delay: 4s;"></div>
        <div class="particle" style="width: 70px; height: 70px; top: 70%; left: 75%; animation-delay: 6s;"></div>
        <div class="particle" style="width: 90px; height: 90px; top: 40%; left: 50%; animation-delay: 8s;"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Title with animation
    st.markdown('<h1 class="hero-title floating">ACS Analytics</h1>', unsafe_allow_html=True)
    st.markdown('<h3 class="hero-tagline">    Hey there! Welcome to ACS Analytics  <span class="emoji-large">👋</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="hero-tagline">Task (1) </p>', unsafe_allow_html=True)
    
    st.markdown('<div style="height: 50px;"></div>', unsafe_allow_html=True)
    
    # Main action buttons - Side by Side
    st.markdown('<div class="button-container">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 4, 1])
    with col2:
        btn_col1, btn_col2 = st.columns(2)
        
        with btn_col1:
            if st.button("📊 Check Analytics", key="analytics_btn", use_container_width=True):
                st.session_state.page = 'analytics'
                st.rerun()
        
        with btn_col2:
            if st.button("🔍 Comparison Dashboard", key="comparison_btn", use_container_width=True):
                st.session_state.page = 'comparison'
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ANALYTICS PAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def analytics_page():
    st.title("📊 Employee Performance Analytics")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Upload Employee Excel Files (up to 12 files)",
        type=['xlsx', 'xls'],
        accept_multiple_files=True,
        key="analytics_uploader"
    )
    
    if uploaded_files:
        # Group files by employee
        employee_data = {}
        
        for file in uploaded_files:
            df = load_excel_file(file)
            if df is not None:
                emp_name, year = extract_employee_year(file.name)
                
                if emp_name not in employee_data:
                    employee_data[emp_name] = {}
                
                employee_data[emp_name][year] = df
        
        # Display analytics for each employee
        for emp_name, years_data in employee_data.items():
            st.markdown(f'<div class="divider"></div>', unsafe_allow_html=True)
            
            with st.expander(f"👤 {emp_name.upper()}", expanded=True):
                # Check if both years exist
                has_2023 = '2023' in years_data
                has_2024 = '2024' in years_data
                
                # Time period selector
                if has_2023 and has_2024:
                    timeframe_options = ["1 Year (12 Months)", "6 Months", "3 Months", "2 Years (24 Months)"]
                else:
                    timeframe_options = ["1 Year (12 Months)", "6 Months", "3 Months"]
                
                selected_timeframe = st.selectbox(
                    "Select Time Period",
                    timeframe_options,
                    key=f"timeframe_{emp_name}"
                )
                
                st.markdown('<div style="height: 15px;"></div>', unsafe_allow_html=True)
                
                # Show predictions if both years exist
                if has_2023 and has_2024:
                    st.markdown("### 🔮 Analysed Predictions for 2025")
                    predictions = predict_next_year(years_data['2023'], years_data['2024'])
                    
                    pred_col1, pred_col2, pred_col3, pred_col4 = st.columns(4)
                    
                    with pred_col1:
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>Predicted Revenue</h4>
                            <h3>₹{predictions['predicted_revenue']}</h3>
                            <p>Growth: {predictions['revenue_growth_rate']}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col2:
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>Predicted Orders</h4>
                            <h3>{predictions['predicted_orders']}</h3>
                            <p>Growth: {predictions['orders_growth_rate']}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col3:
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>Performance Trend</h4>
                            <h3>{predictions['trend']}</h3>
                            <p>Consistency: {predictions['consistency_score']}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col4:
                        acc_color = "🟢" if predictions['accuracy_improvement'] > 0 else "🔴"
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>Accuracy Trend</h4>
                            <h3>{acc_color} {abs(predictions['accuracy_improvement'])}%</h3>
                            <p>{"Improved" if predictions['accuracy_improvement'] > 0 else "Declined"}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
                
                # Handle 2 Years view
                if selected_timeframe == "2 Years (24 Months)" and has_2023 and has_2024:
                    combined_df = combine_years_data(years_data['2023'], years_data['2024'])
                    
                    st.markdown(f"### 📅 Combined View (2023 + 2024)")
                    
                    kpis = calculate_kpis(combined_df)
                    
                    # Display KPI cards in 2 rows
                    kpi_row1_col1, kpi_row1_col2, kpi_row1_col3, kpi_row1_col4 = st.columns(4)
                    
                    with kpi_row1_col1:
                        color = "kpi-green" if kpis['total_act_orders'] >= kpis['total_est_orders'] else "kpi-red"
                        display_kpi_card("Total Actual Orders", f"{kpis['total_act_orders']}", color)
                    
                    with kpi_row1_col2:
                        color = "kpi-green" if kpis['total_act_revenue'] >= kpis['total_est_revenue'] else "kpi-red"
                        display_kpi_card("Total Actual Revenue", f"₹{kpis['total_act_revenue']}", color)
                    
                    with kpi_row1_col3:
                        display_kpi_card("Avg Actual Orders", f"{kpis['avg_act_orders']}", "kpi-blue")
                    
                    with kpi_row1_col4:
                        display_kpi_card("Avg Actual Revenue", f"₹{kpis['avg_act_revenue']}", "kpi-blue")
                    
                    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
                    
                    kpi_row2_col1, kpi_row2_col2, kpi_row2_col3, kpi_row2_col4 = st.columns(4)
                    
                    with kpi_row2_col1:
                        display_kpi_card("Avg Est. Orders", f"{kpis['avg_est_orders']}", "kpi-blue")
                    
                    with kpi_row2_col2:
                        display_kpi_card("Avg Est. Revenue", f"₹{kpis['avg_est_revenue']}", "kpi-blue")
                    
                    with kpi_row2_col3:
                        color = "kpi-green" if kpis['accuracy'] >= 100 else "kpi-red"
                        display_kpi_card("Accuracy", f"{kpis['accuracy']}%", color)
                    
                    with kpi_row2_col4:
                        display_kpi_card("Best Month", f"{kpis['best_month']}", "kpi-blue")
                    
                    st.markdown('<div style="height: 15px;"></div>', unsafe_allow_html=True)
                    
                    # Charts for combined view
                    st.plotly_chart(create_orders_chart(combined_df, "Orders Trend - 2 Years"), use_container_width=True)
                    st.plotly_chart(create_revenue_chart(combined_df, "Revenue - 2 Years"), use_container_width=True)
                    st.plotly_chart(create_accuracy_chart(combined_df, "Accuracy - 2 Years"), use_container_width=True)
                    
                    insights = calculate_insights(combined_df)
                    
                    st.markdown("### 💡 Insights (24 Months)")
                    
                    insight_col1, insight_col2, insight_col3 = st.columns(3)
                    
                    with insight_col1:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #0f9d58;">
                            <h3 style="color: #0f9d58;">✅ {insights['underestimated']}</h3>
                            <p><strong>Underestimated</strong><br>≥110% accuracy<br>Avg: {round(insights['avg_underestimation'], 1)}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with insight_col2:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #FFA726;">
                            <h3 style="color: #FFA726;">🎯 {insights['accurate']}</h3>
                            <p><strong>Accurate</strong><br>90-110% range<br>Consistency: {round(insights['consistency_score'], 1)}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with insight_col3:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #d93025;">
                            <h3 style="color: #d93025;">❌ {insights['overestimated']}</h3>
                            <p><strong>Overestimated</strong><br>&lt;90% accuracy<br>Avg: {round(insights['avg_overestimation'], 1)}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                else:
                    # Single year or filtered view
                    if has_2023 and has_2024:
                        col1, col2 = st.columns(2)
                        columns = [col1, col2]
                        years = ['2023', '2024']
                    else:
                        columns = [st.container()]
                        years = list(years_data.keys())
                    
                    # Display each year's data
                    for idx, year in enumerate(years):
                        if year in years_data:
                            with columns[idx]:
                                df = years_data[year]
                                
                                # Apply timeframe filter
                                df_filtered = filter_by_timeframe(df, selected_timeframe)
                                
                                st.markdown(f"### 📅 Year {year}")
                                
                                # Calculate KPIs
                                kpis = calculate_kpis(df_filtered)
                                
                                # Display KPI cards in 2 rows
                                kpi_col1, kpi_col2, kpi_col3 = st.columns(3)
                                
                                with kpi_col1:
                                    color = "kpi-green" if kpis['total_act_orders'] >= kpis['total_est_orders'] else "kpi-red"
                                    display_kpi_card("Actual Orders", f"{kpis['total_act_orders']}", color)
                                
                                with kpi_col2:
                                    color = "kpi-green" if kpis['total_act_revenue'] >= kpis['total_est_revenue'] else "kpi-red"
                                    display_kpi_card("Actual Revenue", f"₹{kpis['total_act_revenue']}", color)
                                
                                with kpi_col3:
                                    color = "kpi-green" if kpis['accuracy'] >= 100 else "kpi-red"
                                    display_kpi_card("Accuracy", f"{kpis['accuracy']}%", color)
                                
                                st.markdown('<div style="height: 8px;"></div>', unsafe_allow_html=True)
                                
                                kpi_col4, kpi_col5, kpi_col6 = st.columns(3)
                                
                                with kpi_col4:
                                    display_kpi_card("Avg Act. Orders", f"{kpis['avg_act_orders']}", "kpi-blue")
                                
                                with kpi_col5:
                                    display_kpi_card("Avg Act. Revenue", f"₹{kpis['avg_act_revenue']}", "kpi-blue")
                                
                                with kpi_col6:
                                    display_kpi_card("Best Month", f"{kpis['best_month']}", "kpi-blue")
                                
                                st.markdown('<div style="height: 15px;"></div>', unsafe_allow_html=True)
                                
                                # Charts
                                st.plotly_chart(create_orders_chart(df_filtered, f"Orders - {year}"), use_container_width=True)
                                st.plotly_chart(create_revenue_chart(df_filtered, f"Revenue - {year}"), use_container_width=True)
                                st.plotly_chart(create_accuracy_chart(df_filtered, f"Accuracy - {year}"), use_container_width=True)
                                
                                # Insights
                                insights = calculate_insights(df_filtered)
                                
                                st.markdown("### 💡 Insights")
                                
                                insight_col1, insight_col2, insight_col3 = st.columns(3)
                                
                                with insight_col1:
                                    st.markdown(f"""
                                    <div class="insight-box" style="border-left-color: #0f9d58;">
                                        <h3 style="color: #0f9d58;">✅ {insights['underestimated']}</h3>
                                        <p><strong>Underestimated</strong><br>≥110% accuracy<br>Avg: {round(insights['avg_underestimation'], 1)}%</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                
                                with insight_col2:
                                    st.markdown(f"""
                                    <div class="insight-box" style="border-left-color: #FFA726;">
                                        <h3 style="color: #FFA726;">🎯 {insights['accurate']}</h3>
                                        <p><strong>Accurate</strong><br>90-110% range<br>Consistency: {round(insights['consistency_score'], 1)}%</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                
                                with insight_col3:
                                    st.markdown(f"""
                                    <div class="insight-box" style="border-left-color: #d93025;">
                                        <h3 style="color: #d93025;">❌ {insights['overestimated']}</h3>
                                        <p><strong>Overestimated</strong><br>&lt;90% accuracy<br>Avg: {round(insights['avg_overestimation'], 1)}%</p>
                                    </div>
                                    """, unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# COMPARISON DASHBOARD PAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def comparison_page():
    st.markdown('<div class="comparison-header"><h1>🔍 Multi-Employee Comparison Dashboard</h1></div>', unsafe_allow_html=True)
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Upload Employee Excel Files (minimum 2 files)",
        type=['xlsx', 'xls'],
        accept_multiple_files=True,
        key="comparison_uploader"
    )
    
    if uploaded_files and len(uploaded_files) >= 2:
        # Load all files
        all_data = []
        employee_year_map = {}
        employee_both_years = {}
        
        for file in uploaded_files:
            df = load_excel_file(file)
            if df is not None:
                emp_name, year = extract_employee_year(file.name)
                display_name = f"{emp_name.title()} ({year})"
                
                df['Employee_Year'] = display_name
                all_data.append(df)
                employee_year_map[display_name] = (emp_name, year)
                
                # Track employees with both years
                if emp_name not in employee_both_years:
                    employee_both_years[emp_name] = {}
                employee_both_years[emp_name][year] = df
        
        if len(all_data) >= 2:
            # Check if all selected employees have both years
            all_have_both_years = all(('2023' in years and '2024' in years) for years in employee_both_years.values())
            
            # Time period selector
            if all_have_both_years:
                timeframe_options = ["1 Month", "3 Months", "6 Months", "1 Year (12 Months)", "2 Years (24 Months)"]
            else:
                timeframe_options = ["1 Month", "3 Months", "6 Months", "1 Year (12 Months)"]
            
            selected_timeframe = st.selectbox(
                "Select Time Period for Analysis",
                timeframe_options,
                index=3,  # Default to 1 Year
                key="comparison_timeframe"
            )
            
            st.markdown('<div style="height: 15px;"></div>', unsafe_allow_html=True)
            
            # Check for predictions
            employees_with_both_years = {name: years for name, years in employee_both_years.items() if '2023' in years and '2024' in years}
            
            if employees_with_both_years:
                st.markdown("### 🔮 2025 Predictions for Employees with 2-Year Data")
                
                for emp_name, years_dict in employees_with_both_years.items():
                    predictions = predict_next_year(years_dict['2023'], years_dict['2024'])
                    
                    with st.expander(f"📊 {emp_name.title()} - 2025 Forecast", expanded=False):
                        pred_col1, pred_col2, pred_col3, pred_col4 = st.columns(4)
                        
                        with pred_col1:
                            st.markdown(f"""
                            <div class="prediction-card">
                                <h4>Predicted Revenue</h4>
                                <h3>₹{predictions['predicted_revenue']}</h3>
                                <p>2023: ₹{predictions['revenue_2023']}<br>2024: ₹{predictions['revenue_2024']}<br>Growth: {predictions['revenue_growth_rate']}%</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with pred_col2:
                            st.markdown(f"""
                            <div class="prediction-card">
                                <h4>Predicted Orders</h4>
                                <h3>{predictions['predicted_orders']}</h3>
                                <p>2023: {predictions['orders_2023']}<br>2024: {predictions['orders_2024']}<br>Growth: {predictions['orders_growth_rate']}%</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with pred_col3:
                            st.markdown(f"""
                            <div class="prediction-card">
                                <h4>Performance Trend</h4>
                                <h3>{predictions['trend']}</h3>
                                <p>Consistency Score: {predictions['consistency_score']}%<br>Improvement: {predictions['consistency_improvement']:.1f} pts</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with pred_col4:
                            acc_icon = "🟢" if predictions['accuracy_improvement'] > 0 else "🔴"
                            acc_text = "Improved" if predictions['accuracy_improvement'] > 0 else "Declined"
                            st.markdown(f"""
                            <div class="prediction-card">
                                <h4>Accuracy Trend</h4>
                                <h3>{acc_icon} {abs(predictions['accuracy_improvement']):.1f}%</h3>
                                <p>{acc_text} from 2023<br>Estimation getting {"better" if predictions['accuracy_improvement'] > 0 else "worse"}</p>
                            </div>
                            """, unsafe_allow_html=True)
                
                st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
            
            # Handle 2 Years view
            if selected_timeframe == "2 Years (24 Months)" and all_have_both_years:
                st.markdown("### 📊 2-Year Combined Analysis")
                
                # Create combined data for comparison
                combined_comparison_data = []
                for emp_name, years_dict in employee_both_years.items():
                    if '2023' in years_dict and '2024' in years_dict:
                        combined_df = combine_years_data(years_dict['2023'], years_dict['2024'])
                        combined_df['Employee_Year'] = f"{emp_name.title()} (2 Years)"
                        combined_comparison_data.append(combined_df)
                
                # Metric selection
                metric = st.selectbox(
                    "Select Metric to Compare",
                    ["Actual Order", "Actual Revenue", "Estimated Order", "Estimated Revenue", "Accuracy %"],
                    key="metric_2year"
                )
                
                # Chart type toggle
                col1, col2 = st.columns(2)
                with col1:
                    chart_type = st.radio("Chart Type", ["Line Chart", "Bar Chart"], horizontal=True, key="chart_2year")
                
                st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
                
                # Create comparison chart
                fig = go.Figure()
                colors = px.colors.qualitative.Set2
                
                for idx, df in enumerate(combined_comparison_data):
                    emp_name = df['Employee_Year'].iloc[0]
                    
                    if metric == "Accuracy %":
                        y_values = (df['Actual Order'] / df['Estimated Order'].replace(0, 1)) * 100
                    else:
                        y_values = df[metric]
                    
                    if chart_type == "Line Chart":
                        fig.add_trace(go.Scatter(
                            x=df['Year_Month'] if 'Year_Month' in df.columns else df['Month'],
                            y=y_values,
                            mode='lines+markers',
                            name=emp_name,
                            line=dict(width=3, color=colors[idx % len(colors)]),
                            marker=dict(size=8)
                        ))
                    else:
                        fig.add_trace(go.Bar(
                            x=df['Year_Month'] if 'Year_Month' in df.columns else df['Month'],
                            y=y_values,
                            name=emp_name,
                            marker_color=colors[idx % len(colors)]
                        ))
                
                fig.update_layout(
                    title=f"2-Year Comparison: {metric}",
                    xaxis_title="Time Period",
                    yaxis_title=metric,
                    hovermode='x unified',
                    template='plotly_white',
                    height=450,
                    barmode='group' if chart_type == "Bar Chart" else None,
                    font=dict(size=11)
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
            else:
                # Regular single year comparison
                # Multi-select employees
                available_employees = [df['Employee_Year'].iloc[0] for df in all_data]
                selected_employees = st.multiselect(
                    "Select Employees to Compare",
                    available_employees,
                    default=available_employees[:2] if len(available_employees) >= 2 else available_employees
                )
                
                if selected_employees:
                    # Filter data
                    filtered_data = [df for df in all_data if df['Employee_Year'].iloc[0] in selected_employees]
                    
                    # Apply timeframe filter to each employee
                    filtered_data_with_timeframe = []
                    for df in filtered_data:
                        df_filtered = filter_by_timeframe(df, selected_timeframe)
                        filtered_data_with_timeframe.append(df_filtered)
                    
                    # Metric selection
                    metric = st.selectbox(
                        "Select Metric to Compare",
                        ["Actual Order", "Actual Revenue", "Estimated Order", "Estimated Revenue", "Accuracy %"]
                    )
                    
                    # Chart type toggle
                    col1, col2 = st.columns(2)
                    with col1:
                        chart_type = st.radio("Chart Type", ["Line Chart", "Bar Chart"], horizontal=True)
                    
                    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
                    
                    # Create comparison chart
                    fig = go.Figure()
                    
                    colors = px.colors.qualitative.Set2
                    
                    for idx, df in enumerate(filtered_data_with_timeframe):
                        emp_year = df['Employee_Year'].iloc[0]
                        
                        if metric == "Accuracy %":
                            y_values = (df['Actual Order'] / df['Estimated Order'].replace(0, 1)) * 100
                        else:
                            y_values = df[metric]
                        
                        if chart_type == "Line Chart":
                            fig.add_trace(go.Scatter(
                                x=df['Month'],
                                y=y_values,
                                mode='lines+markers',
                                name=emp_year,
                                line=dict(width=3, color=colors[idx % len(colors)]),
                                marker=dict(size=8)
                            ))
                        else:
                            fig.add_trace(go.Bar(
                                x=df['Month'],
                                y=y_values,
                                name=emp_year,
                                marker_color=colors[idx % len(colors)]
                            ))
                    
                    fig.update_layout(
                        title=f"Comparison: {metric} ({selected_timeframe})",
                        xaxis_title="Month",
                        yaxis_title=metric,
                        hovermode='x unified',
                        template='plotly_white',
                        height=450,
                        barmode='group' if chart_type == "Bar Chart" else None,
                        font=dict(size=11)
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
                    
                    # Ranking and Insights
                    st.markdown("### 🏆 Rankings & Insights")
                    
                    # Calculate rankings
                    rankings = []
                    for df in filtered_data_with_timeframe:
                        emp_year = df['Employee_Year'].iloc[0]
                        total_actual_orders = int(df['Actual Order'].sum())
                        total_actual_revenue = int(df['Actual Revenue'].sum())
                        avg_actual_orders = int(df['Actual Order'].mean())
                        avg_actual_revenue = int(df['Actual Revenue'].mean())
                        total_est_orders = int(df['Estimated Order'].sum())
                        avg_accuracy = ((df['Actual Order'].sum() / df['Estimated Order'].sum()) * 100) if df['Estimated Order'].sum() > 0 else 0
                        
                        best_month_idx = df['Actual Revenue'].idxmax()
                        best_month = df.loc[best_month_idx, 'Month']
                        best_month_revenue = int(df.loc[best_month_idx, 'Actual Revenue'])
                        
                        # Calculate over/under estimation metrics
                        df_temp = df.copy()
                        df_temp['monthly_acc'] = (df_temp['Actual Order'] / df_temp['Estimated Order'].replace(0, 1)) * 100
                        underest = len(df_temp[df_temp['monthly_acc'] >= 110])
                        overest = len(df_temp[df_temp['monthly_acc'] < 90])
                        
                        rankings.append({
                            'Employee': emp_year,
                            'Total Orders': total_actual_orders,
                            'Total Revenue': total_actual_revenue,
                            'Avg Orders': avg_actual_orders,
                            'Avg Revenue': avg_actual_revenue,
                            'Accuracy': round(avg_accuracy, 2),
                            'Best Month': best_month,
                            'Underest': underest,
                            'Overest': overest
                        })
                    
                    rankings_df = pd.DataFrame(rankings)
                    
                    # Best performer
                    best_performer = rankings_df.loc[rankings_df['Total Revenue'].idxmax()]
                    worst_performer = rankings_df.loc[rankings_df['Total Revenue'].idxmin()]
                    highest_accuracy = rankings_df.loc[rankings_df['Accuracy'].idxmax()]
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #0f9d58;">
                            <h4>🥇 Best Performer</h4>
                            <h3 style="color: #0f9d58;">{best_performer['Employee']}</h3>
                            <p>Revenue: ₹{best_performer['Total Revenue']}<br>
                            Orders: {best_performer['Total Orders']}<br>
                            Avg Revenue: ₹{best_performer['Avg Revenue']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #1A73E8;">
                            <h4>🎯 Most Accurate</h4>
                            <h3 style="color: #1A73E8;">{highest_accuracy['Employee']}</h3>
                            <p>Accuracy: {highest_accuracy['Accuracy']}%<br>
                            Orders: {highest_accuracy['Total Orders']}<br>
                            Underest: {highest_accuracy['Underest']} months</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col3:
                        st.markdown(f"""
                        <div class="insight-box" style="border-left-color: #d93025;">
                            <h4>📉 Needs Improvement</h4>
                            <h3 style="color: #d93025;">{worst_performer['Employee']}</h3>
                            <p>Revenue: ₹{worst_performer['Total Revenue']}<br>
                            Orders: {worst_performer['Total Orders']}<br>
                            Overest: {worst_performer['Overest']} months</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
                    
                    # Full rankings table
                    st.markdown("### 📊 Complete Rankings Table")
                    
                    rankings_display = rankings_df.copy()
                    rankings_display = rankings_display.sort_values('Total Revenue', ascending=False)
                    rankings_display['Rank'] = range(1, len(rankings_display) + 1)
                    rankings_display = rankings_display[['Rank', 'Employee', 'Total Orders', 'Total Revenue', 'Avg Orders', 'Avg Revenue', 'Accuracy', 'Underest', 'Overest']]
                    
                    st.dataframe(rankings_display, use_container_width=True, hide_index=True)
                    
                    # YoY Comparison if same employee has both years
                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
                    st.markdown("### 📈 Year-over-Year Growth Analysis")
                    
                    # Group by employee name
                    yoy_data = {}
                    for emp_year in selected_employees:
                        emp_name, year = employee_year_map[emp_year]
                        if emp_name not in yoy_data:
                            yoy_data[emp_name] = {}
                        yoy_data[emp_name][year] = emp_year
                    
                    yoy_found = False
                    for emp_name, years in yoy_data.items():
                        if '2023' in years and '2024' in years:
                            yoy_found = True
                            # Get data for both years
                            df_2023 = [df for df in filtered_data_with_timeframe if df['Employee_Year'].iloc[0] == years['2023']][0]
                            df_2024 = [df for df in filtered_data_with_timeframe if df['Employee_Year'].iloc[0] == years['2024']][0]
                            
                            revenue_2023 = df_2023['Actual Revenue'].sum()
                            revenue_2024 = df_2024['Actual Revenue'].sum()
                            orders_2023 = df_2023['Actual Order'].sum()
                            orders_2024 = df_2024['Actual Order'].sum()
                            
                            revenue_growth = ((revenue_2024 - revenue_2023) / revenue_2023 * 100) if revenue_2023 > 0 else 0
                            orders_growth = ((orders_2024 - orders_2023) / orders_2023 * 100) if orders_2023 > 0 else 0
                            
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                rev_color = "#0f9d58" if revenue_growth >= 0 else "#d93025"
                                st.markdown(f"""
                                <div class="insight-box" style="border-left-color: {rev_color};">
                                    <h4>{emp_name.title()}</h4>
                                    <h3 style="color: {rev_color};">Revenue Growth: {revenue_growth:.1f}%</h3>
                                    <p>2023: ₹{int(revenue_2023)} → 2024: ₹{int(revenue_2024)}<br>
                                    Change: ₹{int(revenue_2024 - revenue_2023)}</p>
                                </div>
                                """, unsafe_allow_html=True)
                            
                            with col2:
                                ord_color = "#0f9d58" if orders_growth >= 0 else "#d93025"
                                st.markdown(f"""
                                <div class="insight-box" style="border-left-color: {ord_color};">
                                    <h4>{emp_name.title()}</h4>
                                    <h3 style="color: {ord_color};">Orders Growth: {orders_growth:.1f}%</h3>
                                    <p>2023: {int(orders_2023)} → 2024: {int(orders_2024)}<br>
                                    Change: {int(orders_2024 - orders_2023)} orders</p>
                                </div>
                                """, unsafe_allow_html=True)
                    
                    if not yoy_found:
                        st.info("ℹ️ No year-over-year comparison available. Select employees with both 2023 and 2024 data to see growth trends.")
                else:
                    st.warning("⚠️ Please select at least 2 employees to compare.")
        else:
            st.error("❌ Could not load enough valid files. Please check file format.")
    elif uploaded_files:
        st.warning("⚠️ Please upload at least 2 Excel files for comparison.")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# MAIN APP ROUTER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def main():
    if st.session_state.page == 'home':
        home_page()
    elif st.session_state.page == 'analytics':
        analytics_page()
    elif st.session_state.page == 'comparison':
        comparison_page()

if __name__ == "__main__":
    main()
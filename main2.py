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
import openai
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import warnings
warnings.filterwarnings('ignore')

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PAGE CONFIGURATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.set_page_config(
    page_title="IK Analytics Pro",
    page_icon="🚀",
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
# AI-POWERED FUNCTIONS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def get_ai_insights(employee_data: Dict, kpis: Dict, historical_data: pd.DataFrame) -> str:
    """Get AI-generated insights using OpenAI GPT"""
    try:
        if not openai.api_key:
            return "🔑 Add OpenAI API key in settings to unlock AI insights"
        
        # Prepare context for AI
        revenue_actual = kpis.get('total_act_revenue', 0)
        revenue_estimated = kpis.get('total_est_revenue', 0)
        accuracy = kpis.get('accuracy', 0)
        best_month = kpis.get('best_month', 'N/A')
        best_month_revenue = kpis.get('best_month_revenue', 0)
        worst_month = kpis.get('worst_month', 'N/A')
        worst_month_revenue = kpis.get('worst_month_revenue', 0)
        
        context = f"""
        Employee Performance Analysis:
        - Total Actual Revenue: ₹{revenue_actual:,}
        - Total Estimated Revenue: ₹{revenue_estimated:,}
        - Accuracy Rate: {accuracy}%
        - Best Month: {best_month} (₹{best_month_revenue:,})
        - Worst Month: {worst_month} (₹{worst_month_revenue:,})
        
        Performance Trends:
        {historical_data.tail(6).to_string()}
        
        Please provide:
        1. Three key strengths
        2. Two areas for improvement  
        3. One specific recommendation
        4. Overall performance assessment
        Keep it professional, data-driven, and actionable.
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # Using 3.5 for cost efficiency
            messages=[
                {"role": "system", "content": "You are a expert business analyst providing performance insights."},
                {"role": "user", "content": context}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ AI Insights temporarily unavailable: {str(e)}"

def advanced_ml_prediction(historical_data: pd.DataFrame, features: List[str], target: str) -> Dict:
    """Use machine learning for advanced predictions"""
    try:
        # Prepare data for ML
        df = historical_data.copy()
        df['month_num'] = pd.Categorical(df['Month']).codes
        df['year'] = 2024  # Assuming current year
        
        # Feature engineering
        X = df[['month_num', 'year'] + features]
        y = df[target]
        
        # Train model
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict next 6 months
        future_months = pd.DataFrame({
            'month_num': range(12, 18),
            'year': [2025] * 6
        })
        for feature in features:
            future_months[feature] = df[feature].mean()  # Use average values
        
        future_predictions = model.predict(future_months)
        
        return {
            'predictions': future_predictions.tolist(),
            'next_six_months': future_predictions[:6].tolist(),
            'confidence': min(0.95, model.score(X, y))  # R-squared as confidence
        }
        
    except Exception as e:
        return {'error': str(e)}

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

def enhanced_predict_next_year(df_2023: pd.DataFrame, df_2024: pd.DataFrame) -> Dict:
    """Enhanced prediction with ML"""
    
    # Basic growth calculations
    revenue_2023 = df_2023['Actual Revenue'].sum()
    revenue_2024 = df_2024['Actual Revenue'].sum()
    orders_2023 = df_2023['Actual Order'].sum()
    orders_2024 = df_2024['Actual Order'].sum()
    
    revenue_growth_rate = ((revenue_2024 - revenue_2023) / revenue_2023) if revenue_2023 > 0 else 0
    orders_growth_rate = ((orders_2024 - orders_2023) / orders_2023) if orders_2023 > 0 else 0
    
    # ML-based prediction
    combined_data = pd.concat([df_2023, df_2024])
    ml_prediction = advanced_ml_prediction(
        combined_data, 
        ['Estimated Order', 'Estimated Revenue'], 
        'Actual Revenue'
    )
    
    # Enhanced prediction with confidence
    if 'error' not in ml_prediction:
        predicted_revenue_2025 = int(revenue_2024 * (1 + revenue_growth_rate) * 0.7 + ml_prediction['next_six_months'][0] * 0.3)
        confidence = ml_prediction.get('confidence', 0.7)
    else:
        predicted_revenue_2025 = int(revenue_2024 * (1 + revenue_growth_rate))
        confidence = 0.6
    
    # Calculate trend
    if revenue_growth_rate > 0.2 and confidence > 0.8:
        trend = "🚀 Explosive Growth"
        trend_color = "#00ff00"
    elif revenue_growth_rate > 0.1:
        trend = "📈 Strong Growth"
        trend_color = "#0f9d58"
    elif revenue_growth_rate > 0:
        trend = "📊 Steady Growth"
        trend_color = "#1A73E8"
    elif revenue_growth_rate > -0.1:
        trend = "🟡 Stable"
        trend_color = "#FFA726"
    else:
        trend = "🔻 Declining"
        trend_color = "#d93025"
    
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
        'predicted_orders': int(orders_2024 * (1 + orders_growth_rate)),
        'revenue_growth_rate': round(revenue_growth_rate * 100, 2),
        'orders_growth_rate': round(orders_growth_rate * 100, 2),
        'trend': trend,
        'trend_color': trend_color,
        'accuracy_improvement': round(acc_improvement, 2),
        'consistency_score': round(100 - consistency_2024, 2),
        'consistency_improvement': round(consistency_improvement, 2),
        'revenue_2023': int(revenue_2023),
        'revenue_2024': int(revenue_2024),
        'orders_2023': int(orders_2023),
        'orders_2024': int(orders_2024),
        'confidence_score': round(confidence * 100, 1),
        'ml_predictions': ml_prediction.get('predictions', {})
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
# ENHANCED UI COMPONENTS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def api_settings_section():
    """API configuration section"""
    with st.expander("🔑 OpenAI API Settings", expanded=False):
        st.info("Enable AI features by adding your OpenAI API key:")
        
        openai_key = st.text_input("OpenAI API Key", type="password", 
                                 help="Get your key from https://platform.openai.com/api-keys")
        
        if st.button("Save API Key", use_container_width=True):
            if openai_key:
                st.session_state.openai_api_key = openai_key
                openai.api_key = openai_key
                st.success("✅ OpenAI API key saved for this session!")
            else:
                st.error("Please enter an API key")
        
        st.markdown("""
        <div style="background: #f0f8ff; padding: 15px; border-radius: 10px; border-left: 4px solid #1A73E8;">
            <h4 style="margin: 0 0 10px 0; color: #1A73E8;">💡 Where to get API key:</h4>
            <p style="margin: 0;">Visit: <a href="https://platform.openai.com/api-keys" target="_blank">OpenAI API Keys</a></p>
            <p style="margin: 5px 0 0 0; font-size: 12px; color: #666;">Free credits available for new users</p>
        </div>
        """, unsafe_allow_html=True)

def display_ai_insights_section(employee_name: str, kpis: Dict, historical_data: pd.DataFrame):
    """Display AI-generated insights"""
    st.markdown("### 🤖 AI-Powered Insights")
    
    with st.spinner("Generating AI insights..."):
        ai_insights = get_ai_insights({'name': employee_name}, kpis, historical_data)
    
    # Fix the f-string issue by using separate variables
    employee_title = employee_name.title()
    insights_html = ai_insights.replace('\n', '<br>')
    
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                color: white; padding: 20px; border-radius: 12px; margin: 10px 0;">
        <h4 style="margin: 0 0 15px 0; color: white;">AI Analysis for {employee_title}</h4>
        <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 8px;">
            {insights_html}
        </div>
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
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced title with AI badge
    st.markdown('<h1 class="hero-title floating">IK Analytics <span style="font-size: 40px; vertical-align: super;">AI</span></h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-tagline">AI-Powered Performance Analytics <span class="emoji-large">🚀</span></p>', unsafe_allow_html=True)
    
    st.markdown('<div style="height: 30px;"></div>', unsafe_allow_html=True)
    
    # API Settings
    api_settings_section()
    
    st.markdown('<div style="height: 30px;"></div>', unsafe_allow_html=True)
    
    # Main action buttons
    st.markdown('<div class="button-container">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 4, 1])
    with col2:
        btn_col1, btn_col2 = st.columns(2)
        
        with btn_col1:
            if st.button("📊 AI Analytics Dashboard", key="analytics_btn", use_container_width=True):
                st.session_state.page = 'analytics'
                st.rerun()
        
        with btn_col2:
            if st.button("🔍 Smart Comparison", key="comparison_btn", use_container_width=True):
                st.session_state.page = 'comparison'
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ANALYTICS PAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def analytics_page():
    st.title("🚀 AI-Powered Performance Analytics")
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # API Settings
    api_settings_section()
    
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
            
            with st.expander(f"🤖 {emp_name.upper()} - AI Analysis", expanded=True):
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
                
                # Show enhanced predictions if both years exist
                if has_2023 and has_2024:
                    st.markdown("### 🔮 AI-Powered 2025 Predictions")
                    predictions = enhanced_predict_next_year(years_data['2023'], years_data['2024'])
                    
                    pred_col1, pred_col2, pred_col3, pred_col4 = st.columns(4)
                    
                    with pred_col1:
                        revenue_value = f"₹{predictions['predicted_revenue']:,}"
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>🎯 Predicted Revenue</h4>
                            <h3>{revenue_value}</h3>
                            <p>Growth: {predictions['revenue_growth_rate']}%<br>
                            Confidence: {predictions['confidence_score']}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col2:
                        orders_value = f"{predictions['predicted_orders']:,}"
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>📦 Predicted Orders</h4>
                            <h3>{orders_value}</h3>
                            <p>Growth: {predictions['orders_growth_rate']}%<br>
                            ML Enhanced</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col3:
                        trend_color = predictions['trend_color']
                        st.markdown(f"""
                        <div class="prediction-card" style="border-left: 4px solid {trend_color};">
                            <h4>📈 Performance Trend</h4>
                            <h3>{predictions['trend']}</h3>
                            <p>Consistency: {predictions['consistency_score']}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with pred_col4:
                        acc_color = "🟢" if predictions['accuracy_improvement'] > 0 else "🔴"
                        st.markdown(f"""
                        <div class="prediction-card">
                            <h4>🎯 Accuracy Trend</h4>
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
                    
                    # Display KPI cards
                    kpi_row1_col1, kpi_row1_col2, kpi_row1_col3, kpi_row1_col4 = st.columns(4)
                    
                    with kpi_row1_col1:
                        color = "kpi-green" if kpis['total_act_orders'] >= kpis['total_est_orders'] else "kpi-red"
                        display_kpi_card("Total Actual Orders", f"{kpis['total_act_orders']:,}", color)
                    
                    with kpi_row1_col2:
                        color = "kpi-green" if kpis['total_act_revenue'] >= kpis['total_est_revenue'] else "kpi-red"
                        revenue_display = f"₹{kpis['total_act_revenue']:,}"
                        display_kpi_card("Total Actual Revenue", revenue_display, color)
                    
                    with kpi_row1_col3:
                        display_kpi_card("Avg Actual Orders", f"{kpis['avg_act_orders']:,}", "kpi-blue")
                    
                    with kpi_row1_col4:
                        avg_revenue_display = f"₹{kpis['avg_act_revenue']:,}"
                        display_kpi_card("Avg Actual Revenue", avg_revenue_display, "kpi-blue")
                    
                    st.markdown('<div style="height: 15px;"></div>', unsafe_allow_html=True)
                    
                    # AI Insights Section
                    if openai.api_key:
                        display_ai_insights_section(emp_name, kpis, combined_df)
                    
                    # Charts
                    st.plotly_chart(create_orders_chart(combined_df, "Orders Trend - 2 Years"), use_container_width=True)
                    st.plotly_chart(create_revenue_chart(combined_df, "Revenue - 2 Years"), use_container_width=True)
                
                else:
                    # Single year analysis with AI enhancements
                    if has_2023 and has_2024:
                        col1, col2 = st.columns(2)
                        columns = [col1, col2]
                        years = ['2023', '2024']
                    else:
                        columns = [st.container()]
                        years = list(years_data.keys())
                    
                    for idx, year in enumerate(years):
                        if year in years_data:
                            with columns[idx]:
                                df = years_data[year]
                                df_filtered = filter_by_timeframe(df, selected_timeframe)
                                
                                st.markdown(f"### 📅 Year {year}")
                                
                                kpis = calculate_kpis(df_filtered)
                                
                                # Display KPIs
                                kpi_col1, kpi_col2, kpi_col3 = st.columns(3)
                                with kpi_col1:
                                    color = "kpi-green" if kpis['total_act_orders'] >= kpis['total_est_orders'] else "kpi-red"
                                    display_kpi_card("Actual Orders", f"{kpis['total_act_orders']:,}", color)
                                with kpi_col2:
                                    color = "kpi-green" if kpis['total_act_revenue'] >= kpis['total_est_revenue'] else "kpi-red"
                                    revenue_display = f"₹{kpis['total_act_revenue']:,}"
                                    display_kpi_card("Actual Revenue", revenue_display, color)
                                with kpi_col3:
                                    color = "kpi-green" if kpis['accuracy'] >= 100 else "kpi-red"
                                    display_kpi_card("Accuracy", f"{kpis['accuracy']}%", color)
                                
                                # AI Insights for single year
                                if openai.api_key:
                                    with st.expander("🤖 AI Analysis", expanded=False):
                                        display_ai_insights_section(emp_name, kpis, df_filtered)
                                
                                # Charts
                                st.plotly_chart(create_orders_chart(df_filtered, f"Orders - {year}"), use_container_width=True)
                                st.plotly_chart(create_revenue_chart(df_filtered, f"Revenue - {year}"), use_container_width=True)

def comparison_page():
    st.markdown('<div class="comparison-header"><h1>🔍 AI-Powered Multi-Employee Comparison</h1></div>', unsafe_allow_html=True)
    
    if st.button("← Back to Home"):
        st.session_state.page = 'home'
        st.rerun()
    
    # API Settings
    api_settings_section()
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    st.info("🚀 AI Comparison features coming soon! Currently using the advanced analytics above.")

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
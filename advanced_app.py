import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import folium
from streamlit_folium import st_folium
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Import our advanced analytics
from advanced_analytics import AdvancedMarketAnalytics
from enhanced_data_models import (
    generate_enhanced_market_data, 
    generate_enhanced_competitor_data,
    generate_financial_scenarios,
    generate_risk_factors,
    generate_market_entry_strategies
)

# Configure page
st.set_page_config(
    page_title="Advanced EV Market Analysis Dashboard",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: bold;
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 1rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .insight-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1rem;
        border-radius: 0.8rem;
        margin: 1rem 0;
    }
    .risk-high { background-color: #ff4444; color: white; padding: 0.3rem; border-radius: 0.3rem; }
    .risk-medium { background-color: #ffaa00; color: white; padding: 0.3rem; border-radius: 0.3rem; }
    .risk-low { background-color: #44ff44; color: black; padding: 0.3rem; border-radius: 0.3rem; }
    .strategy-card {
        border: 2px solid #1f77b4;
        border-radius: 1rem;
        padding: 1rem;
        margin: 1rem 0;
        background: rgba(31, 119, 180, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# Initialize analytics engine
@st.cache_resource
def get_analytics_engine():
    return AdvancedMarketAnalytics()

analytics = get_analytics_engine()

# Load enhanced data
@st.cache_data
def load_enhanced_data():
    market_df, regional_df, segments_df = generate_enhanced_market_data()
    competitors_df, tech_df = generate_enhanced_competitor_data()
    scenarios = generate_financial_scenarios()
    risks = generate_risk_factors()
    strategies = generate_market_entry_strategies()
    return market_df, regional_df, segments_df, competitors_df, tech_df, scenarios, risks, strategies

market_data, regional_data, segments_data, competitor_data, tech_data, financial_scenarios, risk_data, strategy_data = load_enhanced_data()

# Sidebar with advanced filters
st.sidebar.markdown('<p style="font-size: 1.5rem; font-weight: bold; color: #1f77b4;">🏍️ Advanced EV Analytics</p>', unsafe_allow_html=True)

# Advanced filtering options
st.sidebar.markdown("### 🔍 Analysis Filters")
analysis_type = st.sidebar.selectbox(
    "Analysis Type",
    ["Executive Dashboard", "Market Forecasting", "Competitive Intelligence", "Risk Assessment", "Strategy Planning", "Regional Analysis"]
)

time_horizon = st.sidebar.selectbox("Time Horizon", ["1 Year", "3 Years", "5 Years", "10 Years"])
confidence_level = st.sidebar.slider("Confidence Level (%)", 80, 99, 95)
scenario_type = st.sidebar.selectbox("Scenario", ["Conservative", "Base_Case", "Optimistic"])

# Main content based on analysis type
if analysis_type == "Executive Dashboard":
    st.markdown('<h1 class="main-header">🏍️ Executive EV Market Dashboard</h1>', unsafe_allow_html=True)
    
    # Executive Summary Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Market Size 2023", "8.5M Units", "39.2%")
        st.markdown("**Penetration**: 24.8%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Market Value", "₹1,348.5B", "40.1%")
        st.markdown("**CAGR**: 35.2%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Entry Investment", "₹8-12B", "Strategy Dependent")
        st.markdown("**ROI**: 25-45%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Break-even", "18-36 Months", "Strategy Dependent")
        st.markdown("**Success Rate**: 60-80%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Interactive Market Overview
    st.subheader("📊 Interactive Market Overview")
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["Market Growth", "Competitive Landscape", "Key Insights"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Interactive growth chart with scenarios
            fig = go.Figure()
            
            years = market_data['Year'].tolist()
            base_values = market_data['Market_Size_Million_Units'].tolist()
            
            # Add historical data
            historical_years = [y for y in years if y <= 2023]
            historical_values = [base_values[i] for i, y in enumerate(years) if y <= 2023]
            
            fig.add_trace(go.Scatter(
                x=historical_years, y=historical_values,
                mode='lines+markers',
                name='Historical',
                line=dict(color='blue', width=3),
                marker=dict(size=8)
            ))
            
            # Add forecast scenarios
            forecast_years = [y for y in years if y > 2023]
            forecast_base = [base_values[i] for i, y in enumerate(years) if y > 2023]
            
            # Conservative scenario
            conservative = [v * 0.8 for v in forecast_base]
            fig.add_trace(go.Scatter(
                x=forecast_years, y=conservative,
                mode='lines',
                name='Conservative',
                line=dict(color='red', dash='dash'),
                fill='tonexty'
            ))
            
            # Optimistic scenario
            optimistic = [v * 1.2 for v in forecast_base]
            fig.add_trace(go.Scatter(
                x=forecast_years, y=optimistic,
                mode='lines',
                name='Optimistic',
                line=dict(color='green', dash='dash'),
                fill='tonexty'
            ))
            
            # Base case
            fig.add_trace(go.Scatter(
                x=forecast_years, y=forecast_base,
                mode='lines+markers',
                name='Base Case',
                line=dict(color='orange', width=2),
                marker=dict(size=6)
            ))
            
            fig.update_layout(
                title="EV Market Growth Scenarios (Million Units)",
                xaxis_title="Year",
                yaxis_title="Market Size (Million Units)",
                height=400,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 🎯 Key Growth Drivers")
            drivers = [
                ("Government Subsidies", 9.2, "🏛️"),
                ("Fuel Price Increase", 8.5, "⛽"),
                ("Battery Technology", 8.1, "🔋"),
                ("Environmental Awareness", 7.8, "🌱"),
                ("Urban Congestion", 7.2, "🚦"),
                ("Charging Infrastructure", 6.9, "⚡")
            ]
            
            for driver, score, icon in drivers:
                st.markdown(f"**{icon} {driver}**")
                st.progress(score/10)
                st.markdown(f"Impact Score: {score}/10")
                st.markdown("---")
    
    with tab2:
        # Advanced competitive analysis
        col1, col2 = st.columns(2)
        
        with col1:
            # Market share with growth trends
            fig = px.pie(
                competitor_data, 
                values='Market_Share_Percent', 
                names='Company',
                title='Market Share Distribution',
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig.update_traces(textposition='inside', textinfo='percent+label')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Competitive positioning bubble chart
            fig = px.scatter(
                competitor_data,
                x='Average_Price_INR',
                y='Battery_Range_KM',
                size='Market_Share_Percent',
                color='Funding_Million_INR',
                hover_name='Company',
                title='Competitive Positioning Matrix',
                labels={
                    'Average_Price_INR': 'Price (₹)',
                    'Battery_Range_KM': 'Range (KM)',
                    'Funding_Million_INR': 'Funding (₹M)'
                },
                size_max=60
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Competitive moats analysis
        st.subheader("🏰 Competitive Moats Analysis")
        moats_data = analytics.competitive_moats_analysis(competitor_data)
        
        moats_df = pd.DataFrame(moats_data).T
        moats_df = moats_df.reset_index().rename(columns={'index': 'Company'})
        
        fig = px.radar(
            moats_df.head(3),  # Top 3 companies
            r=['Technology_Moat', 'Market_Position_Moat', 'Financial_Moat', 'Scale_Moat', 'Brand_Moat'],
            theta=['Technology', 'Market Position', 'Financial', 'Scale', 'Brand'],
            color='Company',
            title='Top 3 Companies - Competitive Moats Radar'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("### 💡 AI-Generated Market Insights")
        
        insights = [
            {
                "title": "🎯 Market Opportunity",
                "content": "The EV two-wheeler market presents a ₹2.3T opportunity by 2030 with 35%+ CAGR. Urban premium and commercial B2B segments show highest growth potential.",
                "impact": "High"
            },
            {
                "title": "⚡ Technology Disruption",
                "content": "Battery technology advancement (5.3 KWh average by 2030) and fast-charging infrastructure will be key differentiators.",
                "impact": "High"
            },
            {
                "title": "🏆 Competitive Dynamics",
                "content": "Market consolidation around 6 major players. Ola Electric leads but faces service network challenges. Opportunity for quality-focused entrants.",
                "impact": "Medium"
            },
            {
                "title": "📍 Regional Opportunities",
                "content": "Maharashtra, Karnataka, and Tamil Nadu represent 45% of market. Rural markets emerging with 25% CAGR.",
                "impact": "Medium"
            }
        ]
        
        for insight in insights:
            impact_color = "risk-high" if insight["impact"] == "High" else "risk-medium"
            st.markdown(f"""
            <div class="insight-box">
                <h4>{insight["title"]}</h4>
                <p>{insight["content"]}</p>
                <span class="{impact_color}">Impact: {insight["impact"]}</span>
            </div>
            """, unsafe_allow_html=True)

elif analysis_type == "Market Forecasting":
    st.markdown('<h1 class="main-header">📈 Advanced Market Forecasting</h1>', unsafe_allow_html=True)
    
    # Monte Carlo Simulation
    st.subheader("🎲 Monte Carlo Market Simulation")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("**Simulation Parameters:**")
        base_size = st.number_input("Current Market Size (M Units)", value=8.5, step=0.1)
        mean_growth = st.slider("Mean Growth Rate", 0.2, 0.6, 0.35, 0.01)
        std_growth = st.slider("Growth Volatility", 0.05, 0.2, 0.1, 0.01)
        forecast_years = st.slider("Forecast Years", 3, 10, 7)
        simulations = st.selectbox("Simulations", [500, 1000, 2000], index=1)
        
        if st.button("Run Monte Carlo Simulation"):
            with st.spinner("Running simulation..."):
                forecast_stats, results_df = analytics.monte_carlo_market_forecast(
                    base_size, mean_growth, std_growth, forecast_years, simulations
                )
                st.session_state.forecast_results = forecast_stats
    
    with col2:
        if 'forecast_results' in st.session_state:
            forecast_stats = st.session_state.forecast_results
            years = list(range(2024, 2024 + forecast_years))
            
            fig = go.Figure()
            
            # Add confidence intervals
            fig.add_trace(go.Scatter(
                x=years, y=forecast_stats['P95'],
                fill=None, mode='lines', line_color='rgba(0,0,0,0)', showlegend=False
            ))
            
            fig.add_trace(go.Scatter(
                x=years, y=forecast_stats['P5'],
                fill='tonexty', mode='lines', line_color='rgba(0,0,0,0)',
                name='90% Confidence Interval', fillcolor='rgba(31,119,180,0.2)'
            ))
            
            fig.add_trace(go.Scatter(
                x=years, y=forecast_stats['P75'],
                fill=None, mode='lines', line_color='rgba(0,0,0,0)', showlegend=False
            ))
            
            fig.add_trace(go.Scatter(
                x=years, y=forecast_stats['P25'],
                fill='tonexty', mode='lines', line_color='rgba(0,0,0,0)',
                name='50% Confidence Interval', fillcolor='rgba(31,119,180,0.4)'
            ))
            
            # Add median line
            fig.add_trace(go.Scatter(
                x=years, y=forecast_stats['P50'],
                mode='lines+markers', name='Median Forecast',
                line=dict(color='red', width=3), marker=dict(size=8)
            ))
            
            fig.update_layout(
                title=f'Monte Carlo Market Forecast ({simulations} Simulations)',
                xaxis_title='Year',
                yaxis_title='Market Size (Million Units)',
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Forecast statistics table
            stats_df = pd.DataFrame({
                'Year': years,
                'P5': forecast_stats['P5'],
                'P25': forecast_stats['P25'],
                'Median': forecast_stats['P50'],
                'P75': forecast_stats['P75'],
                'P95': forecast_stats['P95']
            })
            
            st.dataframe(stats_df.round(2), use_container_width=True)
    
    # Customer Segmentation Forecast
    st.subheader("👥 Customer Segment Forecasting")
    
    segments = analytics.customer_segmentation_analysis(market_data)
    
    segment_names = list(segments.keys())
    segment_sizes_2023 = [segments[s]['current_size_million_units'] for s in segment_names]
    segment_sizes_2030 = [segments[s]['projected_2030_size'] for s in segment_names]
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            x=segment_names, y=segment_sizes_2023,
            title='Current Segment Sizes (2023)',
            labels={'x': 'Segment', 'y': 'Size (Million Units)'}
        )
        fig.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(
            x=segment_names, y=segment_sizes_2030,
            title='Projected Segment Sizes (2030)',
            labels={'x': 'Segment', 'y': 'Size (Million Units)'}
        )
        fig.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Segment details
    st.subheader("📊 Segment Analysis Details")
    
    for segment, data in segments.items():
        with st.expander(f"🎯 {segment.replace('_', ' ')} Segment"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Current Size", f"{data['current_size_million_units']:.1f}M Units")
                st.metric("Market Share", f"{data['size_percent']}%")
            
            with col2:
                st.metric("Growth Rate", f"{data['growth_rate']*100:.1f}%")
                st.metric("2030 Projection", f"{data['projected_2030_size']:.1f}M Units")
            
            with col3:
                st.metric("Price Range", f"₹{data['avg_price_range'][0]:,}-{data['avg_price_range'][1]:,}")
            
            st.markdown("**Key Characteristics:**")
            for char in data['characteristics']:
                st.markdown(f"• {char}")
            
            st.markdown("**Key Features:**")
            for feature in data['key_features']:
                st.markdown(f"• {feature}")

elif analysis_type == "Regional Analysis":
    st.markdown('<h1 class="main-header">🗺️ Regional Market Analysis</h1>', unsafe_allow_html=True)
    
    # India map with state-wise data
    st.subheader("📍 State-wise Market Distribution")
    
    # Create India map
    india_center = [20.5937, 78.9629]
    
    # State coordinates (approximate centers)
    state_coords = {
        'Maharashtra': [19.7515, 75.7139],
        'Karnataka': [15.3173, 75.7139],
        'Tamil Nadu': [11.1271, 78.6569],
        'Delhi': [28.7041, 77.1025],
        'Gujarat': [23.0225, 72.5714],
        'Uttar Pradesh': [26.8467, 80.9462],
        'West Bengal': [22.9868, 87.8550],
        'Rajasthan': [27.0238, 74.2179],
        'Telangana': [18.1124, 79.0193],
        'Kerala': [10.8505, 76.2711]
    }
    
    # Create folium map
    m = folium.Map(location=india_center, zoom_start=5)
    
    for _, row in regional_data.iterrows():
        state = row['State']
        if state in state_coords:
            folium.CircleMarker(
                location=state_coords[state],
                radius=row['Market_Share_Percent'],
                popup=f"{state}<br>Market Share: {row['Market_Share_Percent']}%<br>Units: {row['Units_2023_Thousands']:.0f}K",
                color='blue',
                fill=True,
                fillColor='lightblue',
                fillOpacity=0.7
            ).add_to(m)
    
    # Display map
    map_data = st_folium(m, width=700, height=400)
    
    # Regional analysis charts
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            regional_data.sort_values('Market_Share_Percent', ascending=True),
            x='Market_Share_Percent',
            y='State',
            orientation='h',
            title='Market Share by State (%)',
            color='Market_Share_Percent',
            color_continuous_scale='Blues'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            regional_data,
            x='Charging_Infrastructure_Score',
            y='Policy_Support_Score',
            size='Market_Share_Percent',
            color='Growth_Rate_2023',
            hover_name='State',
            title='Infrastructure vs Policy Support',
            labels={
                'Charging_Infrastructure_Score': 'Infrastructure Score',
                'Policy_Support_Score': 'Policy Score'
            }
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # State-wise detailed analysis
    st.subheader("📊 State-wise Performance Analysis")
    
    selected_states = st.multiselect(
        "Select states for comparison:",
        regional_data['State'].tolist(),
        default=regional_data['State'].head(5).tolist()
    )
    
    if selected_states:
        filtered_data = regional_data[regional_data['State'].isin(selected_states)]
        
        # Multi-metric comparison
        metrics = ['Market_Share_Percent', 'Growth_Rate_2023', 'Charging_Infrastructure_Score', 'Policy_Support_Score']
        
        fig = go.Figure()
        
        for metric in metrics:
            fig.add_trace(go.Scatter(
                x=filtered_data['State'],
                y=filtered_data[metric],
                mode='lines+markers',
                name=metric.replace('_', ' ').title(),
                line=dict(width=3),
                marker=dict(size=8)
            ))
        
        fig.update_layout(
            title='Multi-Metric State Comparison',
            xaxis_title='State',
            yaxis_title='Score/Percentage',
            height=400,
            hovermode='x unified'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Detailed state data
        st.dataframe(filtered_data, use_container_width=True)

elif analysis_type == "Risk Assessment":
    st.markdown('<h1 class="main-header">⚠️ Comprehensive Risk Assessment</h1>', unsafe_allow_html=True)
    
    # Risk matrix visualization
    risks, risk_summary = analytics.risk_assessment_matrix()
    
    # Overall risk dashboard
    st.subheader("🎯 Risk Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_risks = sum(summary['total_risks'] for summary in risk_summary.values())
    high_risks = sum(summary['high_risk_count'] for summary in risk_summary.values())
    avg_risk_score = np.mean([summary['average_risk_score'] for summary in risk_summary.values()])
    
    with col1:
        st.metric("Total Risks Identified", total_risks)
    with col2:
        st.metric("High Risk Items", high_risks, f"{high_risks/total_risks*100:.1f}%")
    with col3:
        st.metric("Average Risk Score", f"{avg_risk_score:.2f}", "Out of 1.0")
    with col4:
        risk_level = "High" if avg_risk_score > 0.4 else "Medium" if avg_risk_score > 0.25 else "Low"
        st.metric("Overall Risk Level", risk_level)
    
    # Risk category analysis
    st.subheader("📊 Risk Analysis by Category")
    
    categories = list(risk_summary.keys())
    avg_scores = [risk_summary[cat]['average_risk_score'] for cat in categories]
    high_counts = [risk_summary[cat]['high_risk_count'] for cat in categories]
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            x=categories, y=avg_scores,
            title='Average Risk Score by Category',
            color=avg_scores,
            color_continuous_scale='Reds'
        )
        fig.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.pie(
            values=high_counts, names=categories,
            title='High Risk Distribution by Category'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed risk analysis
    st.subheader("🔍 Detailed Risk Analysis")
    
    for category, category_risks in risks.items():
        with st.expander(f"📋 {category.replace('_', ' ')}"):
            
            # Create risk dataframe for this category
            risk_list = []
            for risk_name, risk_data in category_risks.items():
                risk_list.append({
                    'Risk': risk_name.replace('_', ' '),
                    'Probability': risk_data['probability'],
                    'Impact': risk_data['impact'],
                    'Risk Score': risk_data['risk_score'],
                    'Mitigation': risk_data['mitigation']
                })
            
            risk_df = pd.DataFrame(risk_list)
            risk_df = risk_df.sort_values('Risk Score', ascending=False)
            
            # Risk matrix for this category
            fig = px.scatter(
                risk_df,
                x='Probability',
                y='Impact',
                size='Risk Score',
                color='Risk Score',
                hover_name='Risk',
                title=f'{category.replace("_", " ")} - Risk Matrix',
                color_continuous_scale='Reds',
                size_max=60
            )
            
            # Add quadrant lines
            fig.add_hline(y=0.5, line_dash="dash", line_color="gray")
            fig.add_vline(x=0.5, line_dash="dash", line_color="gray")
            
            # Add quadrant labels
            fig.add_annotation(x=0.25, y=0.75, text="High Impact<br>Low Probability", showarrow=False, bgcolor="yellow", opacity=0.7)
            fig.add_annotation(x=0.75, y=0.75, text="High Impact<br>High Probability", showarrow=False, bgcolor="red", opacity=0.7)
            fig.add_annotation(x=0.25, y=0.25, text="Low Impact<br>Low Probability", showarrow=False, bgcolor="green", opacity=0.7)
            fig.add_annotation(x=0.75, y=0.25, text="Low Impact<br>High Probability", showarrow=False, bgcolor="orange", opacity=0.7)
            
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Risk details table
            for _, row in risk_df.iterrows():
                risk_level = "risk-high" if row['Risk Score'] > 0.4 else "risk-medium" if row['Risk Score'] > 0.2 else "risk-low"
                st.markdown(f"""
                <div style="border: 1px solid #ddd; padding: 1rem; margin: 0.5rem 0; border-radius: 0.5rem;">
                    <h4>{row['Risk']} <span class="{risk_level}">Score: {row['Risk Score']:.2f}</span></h4>
                    <p><strong>Probability:</strong> {row['Probability']*100:.0f}% | <strong>Impact:</strong> {row['Impact']*100:.0f}%</p>
                    <p><strong>Mitigation Strategy:</strong> {row['Mitigation']}</p>
                </div>
                """, unsafe_allow_html=True)

elif analysis_type == "Strategy Planning":
    st.markdown('<h1 class="main-header">🎯 Strategic Market Entry Planning</h1>', unsafe_allow_html=True)
    
    # Strategy comparison dashboard
    st.subheader("📊 Market Entry Strategy Comparison")
    
    strategy_names = list(strategy_data.keys())
    
    # Strategy metrics comparison
    metrics_data = []
    for strategy, data in strategy_data.items():
        metrics_data.append({
            'Strategy': strategy.replace('_', ' '),
            'Investment (₹B)': data['Investment_Required_Million_INR'] / 1000,
            'Time to Market (Months)': data['Time_to_Market_Months'],
            'Break-even (Months)': data['Break_Even_Timeline_Months'],
            'Success Probability': data['Success_Probability'],
            'Expected ROI (5yr)': data['Financial_Projections']['ROI_5yr'],
            'Market Share (5yr)': data['Expected_Market_Share_5yr'] * 100
        })
    
    metrics_df = pd.DataFrame(metrics_data)
    
    # Multi-metric comparison radar chart
    fig = go.Figure()
    
    for _, row in metrics_df.iterrows():
        # Normalize metrics for radar chart (0-10 scale)
        normalized_values = [
            (15 - row['Investment (₹B)']) / 15 * 10,  # Lower investment is better
            (24 - row['Time to Market (Months)']) / 24 * 10,  # Faster is better
            (48 - row['Break-even (Months)']) / 48 * 10,  # Faster break-even is better
            row['Success Probability'] * 10,  # Higher is better
            row['Expected ROI (5yr)'] * 20,  # Higher is better (scaled)
            row['Market Share (5yr)'] / 15 * 10  # Higher is better
        ]
        
        fig.add_trace(go.Scatterpolar(
            r=normalized_values,
            theta=['Low Investment', 'Fast Market Entry', 'Quick Break-even', 
                   'High Success Rate', 'High ROI', 'High Market Share'],
            fill='toself',
            name=row['Strategy']
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 10])
        ),
        showlegend=True,
        title="Strategy Comparison Radar Chart",
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Strategy details
    st.subheader("📋 Detailed Strategy Analysis")
    
    selected_strategy = st.selectbox("Select Strategy for Detailed Analysis", strategy_names)
    
    if selected_strategy:
        strategy = strategy_data[selected_strategy]
        
        st.markdown(f'<div class="strategy-card">', unsafe_allow_html=True)
        st.markdown(f"### {selected_strategy.replace('_', ' ')}")
        st.markdown(f"**Description:** {strategy['Description']}")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Investment Required", f"₹{strategy['Investment_Required_Million_INR']:,}M")
            st.metric("Time to Market", f"{strategy['Time_to_Market_Months']} months")
            st.metric("Break-even Timeline", f"{strategy['Break_Even_Timeline_Months']} months")
        
        with col2:
            st.metric("Success Probability", f"{strategy['Success_Probability']*100:.0f}%")
            st.metric("Expected Market Share (5yr)", f"{strategy['Expected_Market_Share_5yr']*100:.1f}%")
            st.metric("Revenue Projection (5yr)", f"₹{strategy['Revenue_Projection_5yr_Million_INR']:,}M")
        
        with col3:
            st.metric("Year 1 Revenue", f"₹{strategy['Financial_Projections']['Year_1_Revenue']}M")
            st.metric("Year 5 Revenue", f"₹{strategy['Financial_Projections']['Year_5_Revenue']}M")
            st.metric("5-Year ROI", f"{strategy['Financial_Projections']['ROI_5yr']*100:.0f}%")
        
        st.markdown("**Target Segments:**")
        for segment in strategy['Target_Segments']:
            st.markdown(f"• {segment}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Key Success Factors:**")
            for factor in strategy['Key_Success_Factors']:
                st.markdown(f"✅ {factor}")
        
        with col2:
            st.markdown("**Major Risks:**")
            for risk in strategy['Major_Risks']:
                st.markdown(f"⚠️ {risk}")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Financial projections chart
        st.subheader("💰 Financial Projections")
        
        years = [1, 3, 5]
        revenues = [
            strategy['Financial_Projections']['Year_1_Revenue'],
            strategy['Financial_Projections']['Year_3_Revenue'],
            strategy['Financial_Projections']['Year_5_Revenue']
        ]
        
        fig = px.bar(
            x=years, y=revenues,
            title=f'{selected_strategy.replace("_", " ")} - Revenue Projection',
            labels={'x': 'Year', 'y': 'Revenue (₹M)'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # DCF Valuation
    st.subheader("💎 DCF Valuation Analysis")
    
    if st.button("Calculate DCF Valuation"):
        # Use base case scenario for DCF
        base_scenario = financial_scenarios['Base_Case']
        
        # Generate revenue projections
        market_size_2023 = 8.5  # Million units
        market_share = base_scenario['market_share_target']
        price = base_scenario['avg_selling_price']
        growth_rate = base_scenario['market_growth_rate']
        
        revenue_projections = []
        for year in range(1, 8):  # 7 years
            market_size = market_size_2023 * ((1 + growth_rate) ** year)
            units_sold = market_size * market_share
            revenue = units_sold * price / 1000000  # Convert to millions
            revenue_projections.append(revenue)
        
        dcf_result = analytics.dcf_valuation_model(revenue_projections)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Enterprise Value", f"₹{dcf_result['enterprise_value']:,.0f}M")
            st.metric("PV of Operations", f"₹{dcf_result['pv_operations']:,.0f}M")
            st.metric("PV of Terminal Value", f"₹{dcf_result['pv_terminal']:,.0f}M")
        
        with col2:
            # DCF components chart
            components = ['PV Operations', 'PV Terminal']
            values = [dcf_result['pv_operations'], dcf_result['pv_terminal']]
            
            fig = px.pie(
                values=values, names=components,
                title='Enterprise Value Components'
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        # Cash flow projections
        years = list(range(2024, 2031))
        cash_flows = dcf_result['cash_flows']
        pv_cash_flows = dcf_result['pv_cash_flows']
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=years, y=cash_flows, name='Free Cash Flow', yaxis='y'))
        fig.add_trace(go.Scatter(x=years, y=pv_cash_flows, name='Present Value', yaxis='y2', mode='lines+markers'))
        
        fig.update_layout(
            title='Free Cash Flow Projections',
            xaxis_title='Year',
            yaxis=dict(title='FCF (₹M)', side='left'),
            yaxis2=dict(title='PV (₹M)', side='right', overlaying='y'),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

# Footer with advanced analytics summary
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <h3>🏍️ Advanced EV Market Analysis Dashboard</h3>
    <p><strong>Powered by Advanced Analytics:</strong> Monte Carlo Simulations | Machine Learning Forecasting | Risk Assessment | DCF Valuation</p>
    <p><strong>Data Sources:</strong> Market Research | Competitor Analysis | Financial Modeling | Strategic Planning</p>
    <p>Built for Strategic Decision Making • Real-time Analytics • Consulting-Grade Insights</p>
</div>
""", unsafe_allow_html=True)
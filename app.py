import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import io
import base64
from datetime import datetime, timedelta
import json

# Configure page
st.set_page_config(
    page_title="EV Two-Wheeler Market Analysis Dashboard",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .sidebar-header {
        font-size: 1.2rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'market_data' not in st.session_state:
    st.session_state.market_data = None
if 'competitor_data' not in st.session_state:
    st.session_state.competitor_data = None
if 'financial_assumptions' not in st.session_state:
    st.session_state.financial_assumptions = {}

def load_sample_data():
    """Load sample data for demonstration"""
    # Sample market data (converted to INR)
    years = list(range(2020, 2031))
    market_data = pd.DataFrame({
        'Year': years,
        'Market_Size_Million_Units': [0.1, 0.2, 0.4, 0.8, 1.5, 2.8, 4.2, 6.1, 8.5, 11.2, 14.5],
        'Market_Value_Billion_INR': [12.5, 26.7, 56.8, 120.2, 238.1, 444.2, 666.3, 967.4, 1348.5, 1776.8, 2300.0],
        'Government_Subsidies_Million_INR': [4175, 10020, 20875, 33400, 50100, 66800, 79325, 91850, 100200, 104375, 108550]
    })
    
    # Sample competitor data (converted to INR)
    competitor_data = pd.DataFrame({
        'Company': ['Ola Electric', 'TVS Motor', 'Bajaj Auto', 'Hero Electric', 'Ather Energy', 'Ampere Vehicles'],
        'Market_Share_Percent': [35, 20, 15, 12, 10, 8],
        'Average_Price_INR': [100200, 125250, 150300, 66800, 183700, 83500],
        'Battery_Range_KM': [181, 95, 150, 85, 116, 100],
        'Charging_Time_Hours': [2.5, 4.0, 3.5, 6.0, 2.9, 4.5],
        'Funding_Million_INR': [16700, 4175, 8350, 1253, 10688, 2088],
        'Sales_2023_Units': [50000, 28000, 21000, 17000, 14000, 11000]
    })
    
    return market_data, competitor_data

def calculate_tam_forecast(base_year_size, growth_rate, years):
    """Calculate Total Addressable Market forecast"""
    forecast = []
    for i in range(years):
        tam = base_year_size * ((1 + growth_rate) ** i)
        forecast.append(tam)
    return forecast

def calculate_cagr(start_value, end_value, years):
    """Calculate Compound Annual Growth Rate"""
    return ((end_value / start_value) ** (1/years)) - 1

def create_scenario_analysis(base_case, optimistic_mult=1.3, pessimistic_mult=0.7):
    """Create scenario analysis"""
    return {
        'Pessimistic': [x * pessimistic_mult for x in base_case],
        'Realistic': base_case,
        'Optimistic': [x * optimistic_mult for x in base_case]
    }

def competitor_scoring_matrix(df, weights):
    """Calculate weighted competitor scores"""
    scoring_df = df.copy()
    
    # Normalize metrics (higher is better for all except price and charging time)
    scoring_df['Price_Score'] = (scoring_df['Average_Price_INR'].max() - scoring_df['Average_Price_INR']) / (scoring_df['Average_Price_INR'].max() - scoring_df['Average_Price_INR'].min()) * 10
    scoring_df['Range_Score'] = (scoring_df['Battery_Range_KM'] / scoring_df['Battery_Range_KM'].max()) * 10
    scoring_df['Charging_Score'] = (scoring_df['Charging_Time_Hours'].max() - scoring_df['Charging_Time_Hours']) / (scoring_df['Charging_Time_Hours'].max() - scoring_df['Charging_Time_Hours'].min()) * 10
    scoring_df['Market_Score'] = (scoring_df['Market_Share_Percent'] / scoring_df['Market_Share_Percent'].max()) * 10
    scoring_df['Funding_Score'] = (scoring_df['Funding_Million_INR'] / scoring_df['Funding_Million_INR'].max()) * 10
    
    # Calculate weighted score
    scoring_df['Weighted_Score'] = (
        scoring_df['Price_Score'] * weights['price'] +
        scoring_df['Range_Score'] * weights['range'] +
        scoring_df['Charging_Score'] * weights['charging'] +
        scoring_df['Market_Score'] * weights['market_share'] +
        scoring_df['Funding_Score'] * weights['funding']
    )
    
    return scoring_df

def calculate_break_even(fixed_costs, variable_cost_per_unit, price_per_unit):
    """Calculate break-even analysis"""
    if price_per_unit <= variable_cost_per_unit:
        return None, "Price must be higher than variable cost per unit"
    
    break_even_units = fixed_costs / (price_per_unit - variable_cost_per_unit)
    break_even_revenue = break_even_units * price_per_unit
    
    return {
        'break_even_units': break_even_units,
        'break_even_revenue': break_even_revenue,
        'contribution_margin': price_per_unit - variable_cost_per_unit,
        'contribution_margin_percent': ((price_per_unit - variable_cost_per_unit) / price_per_unit) * 100
    }, None

# Sidebar Navigation
st.sidebar.markdown('<p class="sidebar-header">🏍️ EV Market Analysis</p>', unsafe_allow_html=True)
page = st.sidebar.selectbox(
    "Navigate to:",
    ["🏠 Dashboard Overview", "📊 Market Sizing", "🏆 Competitor Analysis", "💰 Financial Modeling", "📈 Visualizations", "📁 Data Management"]
)

# Main content based on selected page
if page == "🏠 Dashboard Overview":
    st.markdown('<h1 class="main-header">🏍️ EV Two-Wheeler Market Analysis Dashboard</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    ### Welcome to the comprehensive EV Two-Wheeler Market Entry Strategy Analysis Tool
    
    This dashboard provides Bain-style consulting analysis capabilities for evaluating the Indian EV two-wheeler market.
    """)
    
    # Load sample data for overview
    market_data, competitor_data = load_sample_data()
    
    # Key metrics overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Market Size 2023", "8.5M Units", "39.2%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Market Value 2023", "₹1,348.5B", "40.1%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        cagr = calculate_cagr(0.1, 14.5, 10) * 100
        st.metric("CAGR (2020-2030)", f"{cagr:.1f}%", "Strong Growth")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Top Players", "6 Major", "Consolidating")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Quick overview charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Market Growth Trajectory")
        fig = px.line(market_data, x='Year', y='Market_Size_Million_Units', 
                     title='EV Two-Wheeler Market Size (Million Units)')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🏆 Market Share Distribution")
        fig = px.pie(competitor_data, values='Market_Share_Percent', names='Company',
                    title='Current Market Share (%)')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

elif page == "📊 Market Sizing":
    st.header("📊 Market Sizing & Forecasting")
    
    tab1, tab2, tab3 = st.tabs(["TAM Calculation", "Scenario Analysis", "Growth Drivers"])
    
    with tab1:
        st.subheader("Total Addressable Market (TAM) Forecast")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.write("**Model Parameters:**")
            base_year = st.selectbox("Base Year", [2023, 2024, 2025], index=1)
            base_market_size = st.number_input("Base Market Size (Million Units)", value=8.5, step=0.1)
            growth_rate = st.slider("Annual Growth Rate (%)", 15, 50, 35) / 100
            forecast_years = st.slider("Forecast Period (Years)", 3, 10, 7)
            
            # Calculate TAM
            tam_forecast = calculate_tam_forecast(base_market_size, growth_rate, forecast_years)
            years = list(range(base_year, base_year + forecast_years))
            
            # Display CAGR
            cagr = calculate_cagr(tam_forecast[0], tam_forecast[-1], forecast_years-1) * 100
            st.metric("Projected CAGR", f"{cagr:.1f}%")
        
        with col2:
            # Create forecast dataframe
            forecast_df = pd.DataFrame({
                'Year': years,
                'TAM_Million_Units': tam_forecast,
                'TAM_Billion_INR': [x * 158.65 for x in tam_forecast]  # Assuming ₹158,650 average price
            })
            
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            
            fig.add_trace(
                go.Scatter(x=forecast_df['Year'], y=forecast_df['TAM_Million_Units'], 
                          name="Units (Millions)", line=dict(color='blue')),
                secondary_y=False,
            )
            
            fig.add_trace(
                go.Scatter(x=forecast_df['Year'], y=forecast_df['TAM_Billion_INR'], 
                          name="Value (Billion ₹)", line=dict(color='red')),
                secondary_y=True,
            )
            
            fig.update_layout(title="TAM Forecast: Units vs Value", height=400)
            fig.update_xaxes(title_text="Year")
            fig.update_yaxes(title_text="Million Units", secondary_y=False)
            fig.update_yaxes(title_text="Billion ₹", secondary_y=True)
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.dataframe(forecast_df, use_container_width=True)
    
    with tab2:
        st.subheader("Scenario Analysis")
        
        # Create scenarios
        base_case = tam_forecast
        scenarios = create_scenario_analysis(base_case)
        
        scenario_df = pd.DataFrame({
            'Year': years,
            'Pessimistic': scenarios['Pessimistic'],
            'Realistic': scenarios['Realistic'],
            'Optimistic': scenarios['Optimistic']
        })
        
        fig = px.line(scenario_df, x='Year', y=['Pessimistic', 'Realistic', 'Optimistic'],
                     title='Market Size Scenarios (Million Units)')
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(scenario_df, use_container_width=True)
    
    with tab3:
        st.subheader("Growth Drivers Analysis")
        
        drivers_data = {
            'Driver': ['Government Subsidies', 'Fuel Price Increase', 'Environmental Awareness', 
                      'Battery Technology', 'Charging Infrastructure', 'Urban Congestion'],
            'Impact_Score': [9, 8, 7, 8, 6, 7],
            'Timeline': ['Immediate', 'Short-term', 'Long-term', 'Medium-term', 'Medium-term', 'Immediate']
        }
        
        drivers_df = pd.DataFrame(drivers_data)
        
        fig = px.bar(drivers_df, x='Driver', y='Impact_Score', color='Timeline',
                    title='Growth Drivers Impact Assessment')
        fig.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)

elif page == "🏆 Competitor Analysis":
    st.header("🏆 Competitor Benchmarking")
    
    # Load sample competitor data
    _, competitor_data = load_sample_data()
    
    tab1, tab2, tab3 = st.tabs(["Competitor Overview", "Scoring Matrix", "Positioning Map"])
    
    with tab1:
        st.subheader("Competitor Landscape")
        st.dataframe(competitor_data, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.scatter(competitor_data, x='Average_Price_INR', y='Battery_Range_KM',
                           size='Market_Share_Percent', color='Company',
                           title='Price vs Range (Bubble size = Market Share)')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(competitor_data, x='Company', y='Sales_2023_Units',
                        title='2023 Sales Volume by Company')
            fig.update_layout(height=400, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Weighted Scoring Matrix")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.write("**Adjust Weights:**")
            weights = {
                'price': st.slider("Price Competitiveness", 0.0, 1.0, 0.25, 0.05),
                'range': st.slider("Battery Range", 0.0, 1.0, 0.25, 0.05),
                'charging': st.slider("Charging Speed", 0.0, 1.0, 0.20, 0.05),
                'market_share': st.slider("Market Share", 0.0, 1.0, 0.20, 0.05),
                'funding': st.slider("Funding Strength", 0.0, 1.0, 0.10, 0.05)
            }
            
            # Normalize weights to sum to 1
            total_weight = sum(weights.values())
            weights = {k: v/total_weight for k, v in weights.items()}
        
        with col2:
            # Calculate scores
            scoring_df = competitor_scoring_matrix(competitor_data, weights)
            
            # Display results
            results_df = scoring_df[['Company', 'Weighted_Score']].sort_values('Weighted_Score', ascending=False)
            
            fig = px.bar(results_df, x='Company', y='Weighted_Score',
                        title='Competitor Weighted Scores')
            fig.update_layout(height=400, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
            
            st.dataframe(results_df, use_container_width=True)
    
    with tab3:
        st.subheader("Strategic Positioning Map")
        
        # Create radar chart for top 3 competitors
        top_3 = competitor_data.nlargest(3, 'Market_Share_Percent')
        
        categories = ['Price Competitiveness', 'Battery Range', 'Charging Speed', 'Market Share', 'Funding']
        
        fig = go.Figure()
        
        for _, company in top_3.iterrows():
            # Normalize values for radar chart
            values = [
                (competitor_data['Average_Price_INR'].max() - company['Average_Price_INR']) / competitor_data['Average_Price_INR'].max() * 10,
                company['Battery_Range_KM'] / competitor_data['Battery_Range_KM'].max() * 10,
                (competitor_data['Charging_Time_Hours'].max() - company['Charging_Time_Hours']) / competitor_data['Charging_Time_Hours'].max() * 10,
                company['Market_Share_Percent'] / competitor_data['Market_Share_Percent'].max() * 10,
                company['Funding_Million_INR'] / competitor_data['Funding_Million_INR'].max() * 10
            ]
            
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=categories,
                fill='toself',
                name=company['Company']
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 10]
                )),
            showlegend=True,
            title="Top 3 Competitors - Strategic Positioning",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)

elif page == "💰 Financial Modeling":
    st.header("💰 Financial Analysis & Market Entry")
    
    tab1, tab2, tab3 = st.tabs(["Entry Costs", "Break-Even Analysis", "Sensitivity Analysis"])
    
    with tab1:
        st.subheader("Market Entry Cost Estimation")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.write("**Fixed Costs (Million ₹):**")
            manufacturing_setup = st.number_input("Manufacturing Setup", value=4175.0, step=83.5)
            rd_investment = st.number_input("R&D Investment", value=2088.0, step=83.5)
            marketing_launch = st.number_input("Marketing & Launch", value=1253.0, step=83.5)
            regulatory_compliance = st.number_input("Regulatory & Compliance", value=418.0, step=83.5)
            working_capital = st.number_input("Working Capital", value=1670.0, step=83.5)
            
            total_fixed_costs = manufacturing_setup + rd_investment + marketing_launch + regulatory_compliance + working_capital
            
            st.metric("Total Entry Investment", f"₹{total_fixed_costs:.1f}M")
        
        with col2:
            # Cost breakdown chart
            cost_breakdown = {
                'Category': ['Manufacturing', 'R&D', 'Marketing', 'Regulatory', 'Working Capital'],
                'Amount': [manufacturing_setup, rd_investment, marketing_launch, regulatory_compliance, working_capital]
            }
            
            fig = px.pie(pd.DataFrame(cost_breakdown), values='Amount', names='Category',
                        title='Entry Cost Breakdown')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Break-Even Analysis")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.write("**Operating Parameters:**")
            price_per_unit = st.number_input("Selling Price per Unit (₹)", value=125250, step=4175)
            variable_cost = st.number_input("Variable Cost per Unit (₹)", value=83500, step=4175)
            annual_fixed_costs = st.number_input("Annual Fixed Costs (Million ₹)", value=835.0, step=41.75) * 1000000
            
            # Calculate break-even
            break_even_result, error = calculate_break_even(annual_fixed_costs, variable_cost, price_per_unit)
            
            if error:
                st.error(error)
            else:
                st.metric("Break-Even Units", f"{break_even_result['break_even_units']:,.0f}")
                st.metric("Break-Even Revenue", f"₹{break_even_result['break_even_revenue']:,.0f}")
                st.metric("Contribution Margin", f"{break_even_result['contribution_margin_percent']:.1f}%")
        
        with col2:
            if not error:
                # Break-even chart
                units_range = np.arange(0, break_even_result['break_even_units'] * 2, 1000)
                revenue = units_range * price_per_unit
                total_costs = annual_fixed_costs + (units_range * variable_cost)
                profit = revenue - total_costs
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=units_range, y=revenue, name='Revenue', line=dict(color='green')))
                fig.add_trace(go.Scatter(x=units_range, y=total_costs, name='Total Costs', line=dict(color='red')))
                fig.add_trace(go.Scatter(x=units_range, y=profit, name='Profit', line=dict(color='blue')))
                
                fig.add_vline(x=break_even_result['break_even_units'], line_dash="dash", 
                             annotation_text="Break-Even Point")
                
                fig.update_layout(title='Break-Even Analysis', xaxis_title='Units Sold', 
                                yaxis_title='Amount (₹)', height=400)
                st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Sensitivity Analysis")
        
        if 'break_even_result' in locals() and break_even_result:
            # Price sensitivity
            price_range = np.arange(price_per_unit * 0.8, price_per_unit * 1.2, 4175)
            break_even_units_sensitivity = []
            
            for p in price_range:
                if p > variable_cost:
                    be_units = annual_fixed_costs / (p - variable_cost)
                    break_even_units_sensitivity.append(be_units)
                else:
                    break_even_units_sensitivity.append(None)
            
            sensitivity_df = pd.DataFrame({
                'Price': price_range,
                'Break_Even_Units': break_even_units_sensitivity
            })
            
            fig = px.line(sensitivity_df, x='Price', y='Break_Even_Units',
                         title='Price Sensitivity: Impact on Break-Even Units')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

elif page == "📈 Visualizations":
    st.header("📈 Advanced Visualizations")
    
    # Load sample data
    market_data, competitor_data = load_sample_data()
    
    tab1, tab2, tab3 = st.tabs(["Market Trends", "Competitive Landscape", "Financial Projections"])
    
    with tab1:
        st.subheader("Market Growth Trends")
        
        # Multi-metric dashboard
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Market Size Growth', 'Market Value Growth', 
                          'Government Support', 'Growth Rate Analysis'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # Market size
        fig.add_trace(go.Scatter(x=market_data['Year'], y=market_data['Market_Size_Million_Units'],
                               name='Market Size', line=dict(color='blue')), row=1, col=1)
        
        # Market value
        fig.add_trace(go.Scatter(x=market_data['Year'], y=market_data['Market_Value_Billion_INR'],
                               name='Market Value', line=dict(color='green')), row=1, col=2)
        
        # Government subsidies
        fig.add_trace(go.Bar(x=market_data['Year'], y=market_data['Government_Subsidies_Million_INR'],
                           name='Subsidies', marker_color='orange'), row=2, col=1)
        
        # Growth rates
        growth_rates = market_data['Market_Size_Million_Units'].pct_change() * 100
        fig.add_trace(go.Scatter(x=market_data['Year'][1:], y=growth_rates[1:],
                               name='YoY Growth %', line=dict(color='red')), row=2, col=2)
        
        fig.update_layout(height=600, showlegend=False, title_text="EV Two-Wheeler Market Overview")
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Competitive Landscape Analysis")
        
        # Bubble chart: Price vs Range vs Market Share
        fig = px.scatter(competitor_data, x='Average_Price_INR', y='Battery_Range_KM',
                        size='Market_Share_Percent', color='Funding_Million_INR',
                        hover_name='Company', size_max=60,
                        title='Competitive Positioning: Price vs Range (Size=Market Share, Color=Funding)')
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
        
        # Performance matrix
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(competitor_data.sort_values('Market_Share_Percent', ascending=True), 
                        y='Company', x='Market_Share_Percent', orientation='h',
                        title='Market Share Distribution')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.scatter(competitor_data, x='Charging_Time_Hours', y='Battery_Range_KM',
                           size='Sales_2023_Units', color='Company',
                           title='Charging Efficiency vs Range')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Financial Projections Dashboard")
        
        # Create financial projections
        years = list(range(2024, 2031))
        base_revenue = 4175  # Million INR
        growth_scenarios = {
            'Conservative': [base_revenue * (1.2 ** i) for i in range(len(years))],
            'Moderate': [base_revenue * (1.35 ** i) for i in range(len(years))],
            'Aggressive': [base_revenue * (1.5 ** i) for i in range(len(years))]
        }
        
        fig = go.Figure()
        colors = ['red', 'blue', 'green']
        
        for i, (scenario, values) in enumerate(growth_scenarios.items()):
            fig.add_trace(go.Scatter(x=years, y=values, name=f'{scenario} Growth',
                                   line=dict(color=colors[i]), fill='tonexty' if i > 0 else None))
        
        fig.update_layout(title='Revenue Projection Scenarios (Million ₹)', 
                         xaxis_title='Year', yaxis_title='Revenue (Million ₹)', height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # ROI Analysis
        investment_amount = 9604  # From entry costs
        roi_data = []
        for scenario, revenues in growth_scenarios.items():
            cumulative_profit = 0
            for year, revenue in enumerate(revenues):
                profit = revenue * 0.15  # Assuming 15% profit margin
                cumulative_profit += profit
                roi = ((cumulative_profit - investment_amount) / investment_amount) * 100
                roi_data.append({'Year': years[year], 'Scenario': scenario, 'ROI': roi})
        
        roi_df = pd.DataFrame(roi_data)
        fig = px.line(roi_df, x='Year', y='ROI', color='Scenario',
                     title='Return on Investment (ROI) Scenarios')
        fig.add_hline(y=0, line_dash="dash", annotation_text="Break-even ROI")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

elif page == "📁 Data Management":
    st.header("📁 Data Management & Export")
    
    tab1, tab2, tab3 = st.tabs(["Upload Data", "Sample Data", "Export Results"])
    
    with tab1:
        st.subheader("Upload Your Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Market Data Upload:**")
            market_file = st.file_uploader("Upload Market Data CSV", type=['csv'], key='market')
            if market_file:
                try:
                    uploaded_market_data = pd.read_csv(market_file)
                    st.session_state.market_data = uploaded_market_data
                    st.success("Market data uploaded successfully!")
                    st.dataframe(uploaded_market_data.head())
                except Exception as e:
                    st.error(f"Error reading file: {e}")
        
        with col2:
            st.write("**Competitor Data Upload:**")
            competitor_file = st.file_uploader("Upload Competitor Data CSV", type=['csv'], key='competitor')
            if competitor_file:
                try:
                    uploaded_competitor_data = pd.read_csv(competitor_file)
                    st.session_state.competitor_data = uploaded_competitor_data
                    st.success("Competitor data uploaded successfully!")
                    st.dataframe(uploaded_competitor_data.head())
                except Exception as e:
                    st.error(f"Error reading file: {e}")
    
    with tab2:
        st.subheader("Download Sample Templates")
        
        market_data, competitor_data = load_sample_data()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Market Data Template:**")
            st.dataframe(market_data)
            
            # Convert to CSV for download
            csv_market = market_data.to_csv(index=False)
            st.download_button(
                label="Download Market Data Template",
                data=csv_market,
                file_name="ev_market_template.csv",
                mime="text/csv"
            )
        
        with col2:
            st.write("**Competitor Data Template:**")
            st.dataframe(competitor_data)
            
            csv_competitor = competitor_data.to_csv(index=False)
            st.download_button(
                label="Download Competitor Data Template",
                data=csv_competitor,
                file_name="competitor_template.csv",
                mime="text/csv"
            )
    
    with tab3:
        st.subheader("Export Analysis Results")
        
        if st.button("Generate Analysis Report"):
            # Create a comprehensive report
            report_data = {
                'Analysis_Date': [datetime.now().strftime('%Y-%m-%d')],
                'Market_Size_2023': [8.5],
                'Projected_CAGR': [35.2],
                'Top_Competitor': ['Ola Electric'],
                'Market_Leader_Share': [35],
                'Entry_Investment_Required_Million_INR': [9604],
                'Break_Even_Units': [20000],
                'ROI_Year_3': [45.2]
            }
            
            report_df = pd.DataFrame(report_data)
            
            st.write("**Executive Summary Report:**")
            st.dataframe(report_df)
            
            # Download report
            csv_report = report_df.to_csv(index=False)
            st.download_button(
                label="Download Executive Summary",
                data=csv_report,
                file_name=f"ev_analysis_report_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
            
            # Generate detailed insights
            insights = """
            # EV Two-Wheeler Market Analysis - Key Insights
            
            ## Market Opportunity
            - Total Addressable Market projected to reach 14.5M units by 2030
            - Strong CAGR of 35%+ driven by government support and environmental awareness
            - Market value expected to exceed ₹2,300B by 2030
            
            ## Competitive Landscape
            - Ola Electric leads with 35% market share
            - Market consolidating around 6 major players
            - Price range varies from ₹66,800-₹183,700 with battery range 85-181 KM
            
            ## Entry Strategy Recommendations
            - Required investment: ₹9,604M for market entry
            - Target break-even: 20,000 units annually
            - Focus on mid-range segment (₹100,200-₹150,300) with 120+ KM range
            - Partner with charging infrastructure providers
            
            ## Risk Factors
            - Regulatory changes in subsidy policies
            - Battery technology disruption
            - Intense price competition
            """
            
            st.download_button(
                label="Download Detailed Insights",
                data=insights,
                file_name=f"ev_insights_{datetime.now().strftime('%Y%m%d')}.md",
                mime="text/markdown"
            )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>🏍️ EV Two-Wheeler Market Analysis Dashboard | Built for Strategic Market Entry Analysis</p>
    <p>Powered by Streamlit • Data-driven insights for market entry decisions</p>
</div>
""", unsafe_allow_html=True)
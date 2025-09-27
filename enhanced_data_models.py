import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

def generate_enhanced_market_data():
    """Generate comprehensive market data with regional and segmental breakdowns"""
    
    # Base market data with enhanced metrics
    years = list(range(2020, 2031))
    base_data = {
        'Year': years,
        'Market_Size_Million_Units': [0.1, 0.2, 0.4, 0.8, 1.5, 2.8, 4.2, 6.1, 8.5, 11.2, 14.5],
        'Market_Value_Billion_INR': [12.5, 26.7, 56.8, 120.2, 238.1, 444.2, 666.3, 967.4, 1348.5, 1776.8, 2300.0],
        'Government_Subsidies_Million_INR': [4175, 10020, 20875, 33400, 50100, 66800, 79325, 91850, 100200, 104375, 108550],
        'Penetration_Rate_Percent': [0.5, 1.2, 2.1, 3.8, 6.2, 10.1, 14.5, 19.2, 24.8, 30.5, 36.2],
        'Charging_Stations': [500, 1200, 2500, 4800, 8500, 15000, 25000, 40000, 60000, 85000, 120000],
        'Average_Battery_Capacity_KWh': [2.5, 2.7, 2.9, 3.2, 3.5, 3.8, 4.1, 4.4, 4.7, 5.0, 5.3],
        'Manufacturing_Capacity_Million': [0.2, 0.5, 1.0, 2.0, 3.5, 6.0, 9.0, 12.5, 16.0, 20.0, 25.0]
    }
    
    market_df = pd.DataFrame(base_data)
    
    # Regional breakdown data (Top 10 states)
    regional_data = []
    states = ['Maharashtra', 'Karnataka', 'Tamil Nadu', 'Delhi', 'Gujarat', 
              'Uttar Pradesh', 'West Bengal', 'Rajasthan', 'Telangana', 'Kerala']
    
    # Market share by state (2023 data)
    state_shares = [18, 15, 12, 10, 8, 7, 6, 5, 4, 3]  # Remaining 12% distributed among other states
    
    for i, state in enumerate(states):
        regional_data.append({
            'State': state,
            'Market_Share_Percent': state_shares[i],
            'Units_2023_Thousands': market_df.loc[market_df['Year'] == 2023, 'Market_Size_Million_Units'].iloc[0] * 1000 * state_shares[i] / 100,
            'Growth_Rate_2023': np.random.normal(35, 5),  # Base 35% with variation
            'Charging_Infrastructure_Score': np.random.randint(6, 10),
            'Policy_Support_Score': np.random.randint(7, 10),
            'Urban_Rural_Split': f"{np.random.randint(70, 90)}:{np.random.randint(10, 30)}"
        })
    
    regional_df = pd.DataFrame(regional_data)
    
    # Customer segment data
    segment_data = {
        'Segment': ['Urban Premium', 'Urban Mass Market', 'Rural Emerging', 'Commercial B2B', 'Delivery & Logistics'],
        'Size_Percent_2023': [25, 40, 20, 10, 5],
        'CAGR_2020_2030': [45, 35, 25, 55, 65],
        'Average_Price_INR': [180000, 120000, 75000, 150000, 130000],
        'Key_Features': [
            'Premium design, long range, smart features',
            'Affordable, reliable, basic features',
            'Low cost, durability, easy maintenance',
            'Fleet management, high utilization, TCO focus',
            'Cargo capacity, fast charging, route optimization'
        ],
        'Growth_Drivers': [
            'Income growth, environmental awareness',
            'Fuel cost savings, government incentives',
            'Rural electrification, subsidy access',
            'Operating cost reduction, fleet efficiency',
            'E-commerce growth, last-mile delivery'
        ]
    }
    
    segments_df = pd.DataFrame(segment_data)
    
    return market_df, regional_df, segments_df

def generate_enhanced_competitor_data():
    """Generate comprehensive competitor analysis data"""
    
    # Enhanced competitor data
    competitors = [
        {
            'Company': 'Ola Electric',
            'Market_Share_Percent': 35,
            'Average_Price_INR': 100200,
            'Battery_Range_KM': 181,
            'Charging_Time_Hours': 2.5,
            'Funding_Million_INR': 16700,
            'Sales_2023_Units': 50000,
            'Founded_Year': 2017,
            'Headquarters': 'Bangalore',
            'Manufacturing_Capacity': 2000000,
            'Product_Portfolio': 'S1 Pro, S1 Air, S1 X',
            'Key_Strengths': 'Technology, Brand, Manufacturing scale',
            'Key_Weaknesses': 'Service network, Quality issues',
            'Revenue_2023_Million_INR': 5010,
            'EBITDA_Margin_Percent': -15,
            'R_D_Spending_Million_INR': 500,
            'Patent_Count': 150,
            'Service_Centers': 500,
            'Dealer_Network': 800
        },
        {
            'Company': 'TVS Motor',
            'Market_Share_Percent': 20,
            'Average_Price_INR': 125250,
            'Battery_Range_KM': 95,
            'Charging_Time_Hours': 4.0,
            'Funding_Million_INR': 4175,
            'Sales_2023_Units': 28000,
            'Founded_Year': 1978,
            'Headquarters': 'Chennai',
            'Manufacturing_Capacity': 500000,
            'Product_Portfolio': 'iQube Electric, iQube S',
            'Key_Strengths': 'Distribution, Service network, Brand trust',
            'Key_Weaknesses': 'Technology lag, Limited portfolio',
            'Revenue_2023_Million_INR': 3507,
            'EBITDA_Margin_Percent': 8,
            'R_D_Spending_Million_INR': 200,
            'Patent_Count': 80,
            'Service_Centers': 1200,
            'Dealer_Network': 2000
        },
        {
            'Company': 'Bajaj Auto',
            'Market_Share_Percent': 15,
            'Average_Price_INR': 150300,
            'Battery_Range_KM': 150,
            'Charging_Time_Hours': 3.5,
            'Funding_Million_INR': 8350,
            'Sales_2023_Units': 21000,
            'Founded_Year': 1945,
            'Headquarters': 'Pune',
            'Manufacturing_Capacity': 400000,
            'Product_Portfolio': 'Chetak Electric',
            'Key_Strengths': 'Brand heritage, Manufacturing expertise',
            'Key_Weaknesses': 'Late market entry, Limited models',
            'Revenue_2023_Million_INR': 3156,
            'EBITDA_Margin_Percent': 12,
            'R_D_Spending_Million_INR': 180,
            'Patent_Count': 60,
            'Service_Centers': 800,
            'Dealer_Network': 1500
        },
        {
            'Company': 'Hero Electric',
            'Market_Share_Percent': 12,
            'Average_Price_INR': 66800,
            'Battery_Range_KM': 85,
            'Charging_Time_Hours': 6.0,
            'Funding_Million_INR': 1253,
            'Sales_2023_Units': 17000,
            'Founded_Year': 2007,
            'Headquarters': 'New Delhi',
            'Manufacturing_Capacity': 300000,
            'Product_Portfolio': 'Photon, Optima, NYX',
            'Key_Strengths': 'Affordable pricing, Wide portfolio',
            'Key_Weaknesses': 'Quality perception, Technology',
            'Revenue_2023_Million_INR': 1136,
            'EBITDA_Margin_Percent': 5,
            'R_D_Spending_Million_INR': 50,
            'Patent_Count': 25,
            'Service_Centers': 400,
            'Dealer_Network': 600
        },
        {
            'Company': 'Ather Energy',
            'Market_Share_Percent': 10,
            'Average_Price_INR': 183700,
            'Battery_Range_KM': 116,
            'Charging_Time_Hours': 2.9,
            'Funding_Million_INR': 10688,
            'Sales_2023_Units': 14000,
            'Founded_Year': 2013,
            'Headquarters': 'Bangalore',
            'Manufacturing_Capacity': 150000,
            'Product_Portfolio': 'Ather 450X, Ather 450 Plus',
            'Key_Strengths': 'Technology innovation, Premium positioning',
            'Key_Weaknesses': 'Limited scale, High pricing',
            'Revenue_2023_Million_INR': 2571,
            'EBITDA_Margin_Percent': -8,
            'R_D_Spending_Million_INR': 300,
            'Patent_Count': 120,
            'Service_Centers': 150,
            'Dealer_Network': 200
        },
        {
            'Company': 'Ampere Vehicles',
            'Market_Share_Percent': 8,
            'Average_Price_INR': 83500,
            'Battery_Range_KM': 100,
            'Charging_Time_Hours': 4.5,
            'Funding_Million_INR': 2088,
            'Sales_2023_Units': 11000,
            'Founded_Year': 2008,
            'Headquarters': 'Coimbatore',
            'Manufacturing_Capacity': 200000,
            'Product_Portfolio': 'Magnus EX, Zeal EX, Reo Elite',
            'Key_Strengths': 'Regional presence, Affordable range',
            'Key_Weaknesses': 'Limited brand recognition, Technology',
            'Revenue_2023_Million_INR': 919,
            'EBITDA_Margin_Percent': 3,
            'R_D_Spending_Million_INR': 30,
            'Patent_Count': 15,
            'Service_Centers': 250,
            'Dealer_Network': 400
        }
    ]
    
    competitors_df = pd.DataFrame(competitors)
    
    # Technology comparison matrix
    tech_matrix = {
        'Company': competitors_df['Company'].tolist(),
        'Battery_Technology': ['Li-ion NMC', 'Li-ion LFP', 'Li-ion NMC', 'Lead Acid/Li-ion', 'Li-ion NMC', 'Li-ion LFP'],
        'Motor_Type': ['BLDC Hub', 'BLDC Hub', 'BLDC Hub', 'BLDC Hub', 'PMSM', 'BLDC Hub'],
        'Connectivity_Features': ['4G, GPS, OTA', 'Bluetooth, GPS', 'Bluetooth, GPS', 'Basic', '4G, GPS, OTA, IoT', 'Bluetooth'],
        'Charging_Options': ['Fast/Slow', 'Slow only', 'Fast/Slow', 'Slow only', 'Fast/Slow', 'Slow only'],
        'Smart_Features_Score': [9, 6, 6, 3, 10, 4],
        'Build_Quality_Score': [7, 8, 8, 5, 9, 6],
        'After_Sales_Score': [6, 9, 7, 5, 7, 6]
    }
    
    tech_df = pd.DataFrame(tech_matrix)
    
    return competitors_df, tech_df

def generate_financial_scenarios():
    """Generate detailed financial modeling scenarios"""
    
    scenarios = {
        'Conservative': {
            'market_growth_rate': 0.25,
            'market_share_target': 0.05,
            'avg_selling_price': 120000,
            'unit_cost': 85000,
            'fixed_costs_annual': 800,  # Million INR
            'capex_requirement': 6000,  # Million INR
            'working_capital_percent': 0.15,
            'tax_rate': 0.25,
            'discount_rate': 0.12
        },
        'Base_Case': {
            'market_growth_rate': 0.35,
            'market_share_target': 0.08,
            'avg_selling_price': 130000,
            'unit_cost': 88000,
            'fixed_costs_annual': 950,  # Million INR
            'capex_requirement': 8000,  # Million INR
            'working_capital_percent': 0.18,
            'tax_rate': 0.25,
            'discount_rate': 0.12
        },
        'Optimistic': {
            'market_growth_rate': 0.45,
            'market_share_target': 0.12,
            'avg_selling_price': 140000,
            'unit_cost': 90000,
            'fixed_costs_annual': 1100,  # Million INR
            'capex_requirement': 10000,  # Million INR
            'working_capital_percent': 0.20,
            'tax_rate': 0.25,
            'discount_rate': 0.12
        }
    }
    
    return scenarios

def generate_risk_factors():
    """Generate comprehensive risk assessment data"""
    
    risk_categories = {
        'Market_Risks': [
            {'Risk': 'Demand Volatility', 'Probability': 0.3, 'Impact': 0.7, 'Risk_Score': 0.21, 
             'Mitigation': 'Diversified product portfolio', 'Cost_Million_INR': 200},
            {'Risk': 'Competition Intensification', 'Probability': 0.8, 'Impact': 0.6, 'Risk_Score': 0.48,
             'Mitigation': 'Strong differentiation strategy', 'Cost_Million_INR': 500},
            {'Risk': 'Price Wars', 'Probability': 0.4, 'Impact': 0.8, 'Risk_Score': 0.32,
             'Mitigation': 'Cost leadership and efficiency', 'Cost_Million_INR': 300},
            {'Risk': 'Market Saturation', 'Probability': 0.2, 'Impact': 0.9, 'Risk_Score': 0.18,
             'Mitigation': 'Geographic expansion', 'Cost_Million_INR': 800}
        ],
        'Technology_Risks': [
            {'Risk': 'Battery Technology Disruption', 'Probability': 0.7, 'Impact': 0.8, 'Risk_Score': 0.56,
             'Mitigation': 'R&D investment and partnerships', 'Cost_Million_INR': 1000},
            {'Risk': 'Charging Infrastructure Lag', 'Probability': 0.5, 'Impact': 0.6, 'Risk_Score': 0.30,
             'Mitigation': 'Infrastructure partnerships', 'Cost_Million_INR': 400},
            {'Risk': 'Technology Obsolescence', 'Probability': 0.3, 'Impact': 0.9, 'Risk_Score': 0.27,
             'Mitigation': 'Continuous innovation', 'Cost_Million_INR': 600},
            {'Risk': 'Cybersecurity Threats', 'Probability': 0.4, 'Impact': 0.5, 'Risk_Score': 0.20,
             'Mitigation': 'Security protocols', 'Cost_Million_INR': 150}
        ],
        'Regulatory_Risks': [
            {'Risk': 'Subsidy Reduction', 'Probability': 0.6, 'Impact': 0.7, 'Risk_Score': 0.42,
             'Mitigation': 'Cost reduction initiatives', 'Cost_Million_INR': 400},
            {'Risk': 'Policy Changes', 'Probability': 0.4, 'Impact': 0.6, 'Risk_Score': 0.24,
             'Mitigation': 'Government relations', 'Cost_Million_INR': 100},
            {'Risk': 'Safety Regulations', 'Probability': 0.3, 'Impact': 0.5, 'Risk_Score': 0.15,
             'Mitigation': 'Proactive compliance', 'Cost_Million_INR': 200},
            {'Risk': 'Import Duty Changes', 'Probability': 0.5, 'Impact': 0.4, 'Risk_Score': 0.20,
             'Mitigation': 'Local sourcing strategy', 'Cost_Million_INR': 250}
        ],
        'Operational_Risks': [
            {'Risk': 'Supply Chain Disruption', 'Probability': 0.4, 'Impact': 0.8, 'Risk_Score': 0.32,
             'Mitigation': 'Supplier diversification', 'Cost_Million_INR': 300},
            {'Risk': 'Quality Issues', 'Probability': 0.3, 'Impact': 0.7, 'Risk_Score': 0.21,
             'Mitigation': 'Quality management systems', 'Cost_Million_INR': 250},
            {'Risk': 'Talent Shortage', 'Probability': 0.6, 'Impact': 0.5, 'Risk_Score': 0.30,
             'Mitigation': 'Talent development programs', 'Cost_Million_INR': 150},
            {'Risk': 'Manufacturing Delays', 'Probability': 0.4, 'Impact': 0.6, 'Risk_Score': 0.24,
             'Mitigation': 'Project management excellence', 'Cost_Million_INR': 200}
        ]
    }
    
    return risk_categories

def generate_market_entry_strategies():
    """Generate detailed market entry strategy options"""
    
    strategies = {
        'Premium_Differentiation': {
            'Description': 'Enter with premium, technology-focused products targeting affluent urban customers',
            'Target_Segments': ['Urban Premium', 'Commercial B2B'],
            'Investment_Required_Million_INR': 12000,
            'Time_to_Market_Months': 18,
            'Break_Even_Timeline_Months': 36,
            'Expected_Market_Share_5yr': 0.08,
            'Revenue_Projection_5yr_Million_INR': 15000,
            'Success_Probability': 0.6,
            'Key_Success_Factors': [
                'Technology leadership in battery and connectivity',
                'Premium brand positioning and marketing',
                'Superior customer experience and service',
                'Strategic partnerships with luxury brands'
            ],
            'Major_Risks': [
                'High competition from established premium players',
                'Market acceptance of premium pricing',
                'Technology disruption risk',
                'Economic downturn impact on luxury spending'
            ],
            'Financial_Projections': {
                'Year_1_Revenue': 500,
                'Year_3_Revenue': 4000,
                'Year_5_Revenue': 15000,
                'Peak_EBITDA_Margin': 0.18,
                'ROI_5yr': 0.25
            }
        },
        'Mass_Market_Entry': {
            'Description': 'Focus on affordable, reliable products for mainstream market penetration',
            'Target_Segments': ['Urban Mass Market', 'Rural Emerging'],
            'Investment_Required_Million_INR': 8000,
            'Time_to_Market_Months': 12,
            'Break_Even_Timeline_Months': 24,
            'Expected_Market_Share_5yr': 0.12,
            'Revenue_Projection_5yr_Million_INR': 18000,
            'Success_Probability': 0.7,
            'Key_Success_Factors': [
                'Cost-effective manufacturing and supply chain',
                'Extensive distribution network',
                'Competitive pricing strategy',
                'Strong after-sales service network'
            ],
            'Major_Risks': [
                'Intense price competition',
                'Margin pressure from cost competition',
                'Quality perception challenges',
                'Distribution network establishment costs'
            ],
            'Financial_Projections': {
                'Year_1_Revenue': 800,
                'Year_3_Revenue': 6000,
                'Year_5_Revenue': 18000,
                'Peak_EBITDA_Margin': 0.12,
                'ROI_5yr': 0.35
            }
        },
        'B2B_Commercial_Focus': {
            'Description': 'Specialize in commercial and fleet solutions with focus on TCO optimization',
            'Target_Segments': ['Commercial B2B', 'Delivery & Logistics'],
            'Investment_Required_Million_INR': 6000,
            'Time_to_Market_Months': 9,
            'Break_Even_Timeline_Months': 18,
            'Expected_Market_Share_5yr': 0.15,
            'Revenue_Projection_5yr_Million_INR': 12000,
            'Success_Probability': 0.8,
            'Key_Success_Factors': [
                'Fleet management and telematics solutions',
                'Superior total cost of ownership',
                'Strong B2B sales and service capabilities',
                'Financing and leasing partnerships'
            ],
            'Major_Risks': [
                'Limited addressable market size',
                'Customer concentration risk',
                'Technology requirements complexity',
                'Long sales cycles'
            ],
            'Financial_Projections': {
                'Year_1_Revenue': 600,
                'Year_3_Revenue': 4500,
                'Year_5_Revenue': 12000,
                'Peak_EBITDA_Margin': 0.22,
                'ROI_5yr': 0.45
            }
        },
        'Partnership_JV_Strategy': {
            'Description': 'Enter through strategic partnerships or joint ventures with established players',
            'Target_Segments': ['Urban Mass Market', 'Urban Premium'],
            'Investment_Required_Million_INR': 4000,
            'Time_to_Market_Months': 6,
            'Break_Even_Timeline_Months': 15,
            'Expected_Market_Share_5yr': 0.06,
            'Revenue_Projection_5yr_Million_INR': 9000,
            'Success_Probability': 0.75,
            'Key_Success_Factors': [
                'Strategic partner selection and alignment',
                'Effective synergy realization',
                'Rapid market access through partner network',
                'Shared technology and manufacturing capabilities'
            ],
            'Major_Risks': [
                'Partner dependency and control issues',
                'Conflicting strategic objectives',
                'Integration challenges',
                'Limited differentiation opportunities'
            ],
            'Financial_Projections': {
                'Year_1_Revenue': 400,
                'Year_3_Revenue': 3000,
                'Year_5_Revenue': 9000,
                'Peak_EBITDA_Margin': 0.15,
                'ROI_5yr': 0.30
            }
        }
    }
    
    return strategies

# Save all enhanced data to files
def save_enhanced_datasets():
    """Save all enhanced datasets to CSV files"""
    
    # Generate all datasets
    market_df, regional_df, segments_df = generate_enhanced_market_data()
    competitors_df, tech_df = generate_enhanced_competitor_data()
    scenarios = generate_financial_scenarios()
    risks = generate_risk_factors()
    strategies = generate_market_entry_strategies()
    
    # Save to CSV files
    market_df.to_csv('/workspace/streamlit_template/sample_data/enhanced_market_data.csv', index=False)
    regional_df.to_csv('/workspace/streamlit_template/sample_data/regional_analysis.csv', index=False)
    segments_df.to_csv('/workspace/streamlit_template/sample_data/customer_segments.csv', index=False)
    competitors_df.to_csv('/workspace/streamlit_template/sample_data/enhanced_competitors.csv', index=False)
    tech_df.to_csv('/workspace/streamlit_template/sample_data/technology_matrix.csv', index=False)
    
    # Save JSON files for complex data structures
    with open('/workspace/streamlit_template/sample_data/financial_scenarios.json', 'w') as f:
        json.dump(scenarios, f, indent=2)
    
    with open('/workspace/streamlit_template/sample_data/risk_assessment.json', 'w') as f:
        json.dump(risks, f, indent=2)
    
    with open('/workspace/streamlit_template/sample_data/market_strategies.json', 'w') as f:
        json.dump(strategies, f, indent=2)
    
    print("Enhanced datasets saved successfully!")
    return market_df, regional_df, segments_df, competitors_df, tech_df

if __name__ == "__main__":
    save_enhanced_datasets()
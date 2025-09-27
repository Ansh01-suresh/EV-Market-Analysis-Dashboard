import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class AdvancedMarketAnalytics:
    """Advanced analytics engine for EV market analysis"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
        
    def monte_carlo_market_forecast(self, base_size, mean_growth, std_growth, years, simulations=1000):
        """
        Monte Carlo simulation for market forecasting with uncertainty quantification
        """
        results = []
        
        for _ in range(simulations):
            forecast = [base_size]
            current_size = base_size
            
            for year in range(years):
                # Random growth rate from normal distribution
                growth_rate = np.random.normal(mean_growth, std_growth)
                # Add market volatility and external shocks
                volatility = np.random.normal(0, 0.05)  # 5% volatility
                shock = np.random.choice([0, -0.15, 0.1], p=[0.8, 0.1, 0.1])  # Rare shocks
                
                total_growth = growth_rate + volatility + shock
                current_size = current_size * (1 + total_growth)
                forecast.append(current_size)
            
            results.append(forecast[1:])  # Exclude base year
        
        results_df = pd.DataFrame(results)
        
        # Calculate confidence intervals
        percentiles = [5, 25, 50, 75, 95]
        forecast_stats = {}
        
        for p in percentiles:
            forecast_stats[f'P{p}'] = results_df.quantile(p/100, axis=0).values
        
        forecast_stats['mean'] = results_df.mean(axis=0).values
        forecast_stats['std'] = results_df.std(axis=0).values
        
        return forecast_stats, results_df
    
    def arima_forecast(self, historical_data, periods=7):
        """
        ARIMA-style forecasting using exponential smoothing
        """
        # Simple exponential smoothing implementation
        alpha = 0.3  # Smoothing parameter
        
        smoothed = [historical_data[0]]
        for i in range(1, len(historical_data)):
            smoothed.append(alpha * historical_data[i] + (1 - alpha) * smoothed[i-1])
        
        # Trend calculation
        trend = np.mean(np.diff(historical_data[-5:]))  # Last 5 periods trend
        
        # Generate forecast
        forecast = []
        last_value = smoothed[-1]
        
        for i in range(periods):
            # Add trend and seasonal adjustment
            seasonal_factor = 1 + 0.1 * np.sin(2 * np.pi * i / 12)  # Monthly seasonality
            next_value = last_value + trend * (i + 1) * seasonal_factor
            forecast.append(max(0, next_value))  # Ensure non-negative
        
        return forecast
    
    def customer_segmentation_analysis(self, market_data):
        """
        Advanced customer segmentation based on multiple factors
        """
        segments = {
            'Urban_Premium': {
                'size_percent': 25,
                'avg_price_range': (150000, 250000),
                'growth_rate': 0.45,
                'characteristics': ['High income', 'Tech-savvy', 'Environmental conscious'],
                'key_features': ['Long range', 'Fast charging', 'Smart features']
            },
            'Urban_Mass_Market': {
                'size_percent': 40,
                'avg_price_range': (80000, 150000),
                'growth_rate': 0.35,
                'characteristics': ['Middle income', 'Daily commuters', 'Cost conscious'],
                'key_features': ['Affordable pricing', 'Reliable performance', 'Low maintenance']
            },
            'Rural_Emerging': {
                'size_percent': 20,
                'avg_price_range': (50000, 100000),
                'growth_rate': 0.25,
                'characteristics': ['Price sensitive', 'Basic needs', 'Infrastructure limited'],
                'key_features': ['Low cost', 'Durability', 'Easy service']
            },
            'Commercial_B2B': {
                'size_percent': 15,
                'avg_price_range': (100000, 200000),
                'growth_rate': 0.55,
                'characteristics': ['Fleet operators', 'Delivery services', 'ROI focused'],
                'key_features': ['High utilization', 'Low operating cost', 'Fleet management']
            }
        }
        
        # Calculate segment-wise market sizes
        total_market = market_data['Market_Size_Million_Units'].iloc[-1]
        
        for segment, data in segments.items():
            data['current_size_million_units'] = total_market * data['size_percent'] / 100
            data['projected_2030_size'] = data['current_size_million_units'] * (1 + data['growth_rate']) ** 7
        
        return segments
    
    def competitive_moats_analysis(self, competitor_data):
        """
        Analyze competitive advantages and moats
        """
        moats_framework = {}
        
        for _, company in competitor_data.iterrows():
            company_name = company['Company']
            
            # Technology moat (based on range and charging)
            tech_score = (company['Battery_Range_KM'] / competitor_data['Battery_Range_KM'].max() * 5 +
                         (competitor_data['Charging_Time_Hours'].max() - company['Charging_Time_Hours']) / 
                         competitor_data['Charging_Time_Hours'].max() * 5)
            
            # Market position moat
            market_score = company['Market_Share_Percent'] / competitor_data['Market_Share_Percent'].max() * 10
            
            # Financial moat (funding strength)
            financial_score = company['Funding_Million_INR'] / competitor_data['Funding_Million_INR'].max() * 10
            
            # Scale moat (sales volume)
            scale_score = company['Sales_2023_Units'] / competitor_data['Sales_2023_Units'].max() * 10
            
            # Brand/pricing moat (premium pricing ability)
            brand_score = company['Average_Price_INR'] / competitor_data['Average_Price_INR'].mean() * 5
            
            moats_framework[company_name] = {
                'Technology_Moat': round(tech_score, 1),
                'Market_Position_Moat': round(market_score, 1),
                'Financial_Moat': round(financial_score, 1),
                'Scale_Moat': round(scale_score, 1),
                'Brand_Moat': round(brand_score, 1),
                'Overall_Moat_Score': round((tech_score + market_score + financial_score + scale_score + brand_score) / 5, 1)
            }
        
        return moats_framework
    
    def dcf_valuation_model(self, revenue_projections, growth_rates, discount_rate=0.12, terminal_growth=0.03):
        """
        Discounted Cash Flow model for market entry valuation
        """
        years = len(revenue_projections)
        cash_flows = []
        
        for i, revenue in enumerate(revenue_projections):
            # Assume EBITDA margin improves over time
            ebitda_margin = min(0.15 + i * 0.02, 0.25)  # 15% to 25%
            ebitda = revenue * ebitda_margin
            
            # Tax and capex assumptions
            tax_rate = 0.25
            capex_rate = 0.08  # 8% of revenue
            
            # Free cash flow calculation
            fcf = ebitda * (1 - tax_rate) - revenue * capex_rate
            cash_flows.append(fcf)
        
        # Present value of cash flows
        pv_cash_flows = []
        for i, fcf in enumerate(cash_flows):
            pv = fcf / ((1 + discount_rate) ** (i + 1))
            pv_cash_flows.append(pv)
        
        # Terminal value
        terminal_fcf = cash_flows[-1] * (1 + terminal_growth)
        terminal_value = terminal_fcf / (discount_rate - terminal_growth)
        pv_terminal = terminal_value / ((1 + discount_rate) ** years)
        
        # Total enterprise value
        enterprise_value = sum(pv_cash_flows) + pv_terminal
        
        return {
            'cash_flows': cash_flows,
            'pv_cash_flows': pv_cash_flows,
            'terminal_value': terminal_value,
            'enterprise_value': enterprise_value,
            'pv_operations': sum(pv_cash_flows),
            'pv_terminal': pv_terminal
        }
    
    def risk_assessment_matrix(self):
        """
        Comprehensive risk assessment for market entry
        """
        risks = {
            'Market_Risks': {
                'Demand_Volatility': {'probability': 0.3, 'impact': 0.7, 'mitigation': 'Diversified product portfolio'},
                'Competition_Intensification': {'probability': 0.8, 'impact': 0.6, 'mitigation': 'Strong differentiation strategy'},
                'Price_Wars': {'probability': 0.4, 'impact': 0.8, 'mitigation': 'Cost leadership and efficiency'},
                'Market_Saturation': {'probability': 0.2, 'impact': 0.9, 'mitigation': 'Geographic expansion'}
            },
            'Regulatory_Risks': {
                'Subsidy_Reduction': {'probability': 0.6, 'impact': 0.7, 'mitigation': 'Cost reduction initiatives'},
                'Policy_Changes': {'probability': 0.4, 'impact': 0.6, 'mitigation': 'Government relations'},
                'Safety_Regulations': {'probability': 0.3, 'impact': 0.5, 'mitigation': 'Proactive compliance'},
                'Import_Duties': {'probability': 0.5, 'impact': 0.4, 'mitigation': 'Local manufacturing'}
            },
            'Technology_Risks': {
                'Battery_Technology_Disruption': {'probability': 0.7, 'impact': 0.8, 'mitigation': 'R&D investment'},
                'Charging_Infrastructure_Lag': {'probability': 0.5, 'impact': 0.6, 'mitigation': 'Partnership strategy'},
                'Obsolescence': {'probability': 0.3, 'impact': 0.9, 'mitigation': 'Continuous innovation'},
                'IP_Infringement': {'probability': 0.2, 'impact': 0.7, 'mitigation': 'Patent portfolio'}
            },
            'Operational_Risks': {
                'Supply_Chain_Disruption': {'probability': 0.4, 'impact': 0.8, 'mitigation': 'Supplier diversification'},
                'Quality_Issues': {'probability': 0.3, 'impact': 0.7, 'mitigation': 'Quality systems'},
                'Talent_Shortage': {'probability': 0.6, 'impact': 0.5, 'mitigation': 'Talent development'},
                'Manufacturing_Delays': {'probability': 0.4, 'impact': 0.6, 'mitigation': 'Project management'}
            }
        }
        
        # Calculate risk scores
        risk_summary = {}
        for category, category_risks in risks.items():
            total_risk_score = 0
            risk_count = len(category_risks)
            
            for risk_name, risk_data in category_risks.items():
                risk_score = risk_data['probability'] * risk_data['impact']
                risk_data['risk_score'] = round(risk_score, 2)
                total_risk_score += risk_score
            
            risk_summary[category] = {
                'average_risk_score': round(total_risk_score / risk_count, 2),
                'total_risks': risk_count,
                'high_risk_count': sum(1 for r in category_risks.values() if r['risk_score'] > 0.5)
            }
        
        return risks, risk_summary
    
    def market_entry_strategy_framework(self, market_segments, competitive_moats, risk_assessment):
        """
        Strategic framework for market entry decisions
        """
        strategy_options = {
            'Premium_Differentiation': {
                'target_segments': ['Urban_Premium', 'Commercial_B2B'],
                'investment_required': 12000,  # Million INR
                'time_to_market': 18,  # months
                'break_even_timeline': 36,  # months
                'success_probability': 0.6,
                'key_success_factors': ['Technology leadership', 'Brand building', 'Premium positioning'],
                'risks': ['High competition', 'Market acceptance'],
                'expected_roi_3yr': 0.25
            },
            'Mass_Market_Entry': {
                'target_segments': ['Urban_Mass_Market', 'Rural_Emerging'],
                'investment_required': 8000,  # Million INR
                'time_to_market': 12,  # months
                'break_even_timeline': 24,  # months
                'success_probability': 0.7,
                'key_success_factors': ['Cost optimization', 'Distribution network', 'Affordability'],
                'risks': ['Price competition', 'Margin pressure'],
                'expected_roi_3yr': 0.35
            },
            'Niche_B2B_Focus': {
                'target_segments': ['Commercial_B2B'],
                'investment_required': 6000,  # Million INR
                'time_to_market': 9,  # months
                'break_even_timeline': 18,  # months
                'success_probability': 0.8,
                'key_success_factors': ['Fleet partnerships', 'Service excellence', 'TCO optimization'],
                'risks': ['Limited market size', 'Customer concentration'],
                'expected_roi_3yr': 0.45
            },
            'Partnership_JV': {
                'target_segments': ['Urban_Mass_Market', 'Urban_Premium'],
                'investment_required': 4000,  # Million INR
                'time_to_market': 6,  # months
                'break_even_timeline': 15,  # months
                'success_probability': 0.75,
                'key_success_factors': ['Partner selection', 'Synergy realization', 'Market access'],
                'risks': ['Partner dependency', 'Control issues'],
                'expected_roi_3yr': 0.30
            }
        }
        
        # Score each strategy
        for strategy, details in strategy_options.items():
            # Calculate attractiveness score
            roi_score = details['expected_roi_3yr'] * 10
            probability_score = details['success_probability'] * 10
            speed_score = (24 - details['time_to_market']) / 24 * 10
            investment_score = (15000 - details['investment_required']) / 15000 * 10
            
            details['attractiveness_score'] = round(
                (roi_score * 0.3 + probability_score * 0.3 + speed_score * 0.2 + investment_score * 0.2), 1
            )
        
        return strategy_options
    
    def predictive_market_model(self, historical_data, external_factors=None):
        """
        Machine learning model for market prediction
        """
        # Prepare features
        df = pd.DataFrame(historical_data)
        df['Year_Index'] = range(len(df))
        df['Growth_Rate'] = df['Market_Size_Million_Units'].pct_change().fillna(0)
        df['Subsidy_Impact'] = df['Government_Subsidies_Million_INR'] / df['Market_Value_Billion_INR']
        df['Market_Maturity'] = df['Year_Index'] / len(df)
        
        # Add external factors if provided
        if external_factors:
            for factor, values in external_factors.items():
                df[factor] = values
        
        # Features for prediction
        feature_cols = ['Year_Index', 'Growth_Rate', 'Subsidy_Impact', 'Market_Maturity']
        if external_factors:
            feature_cols.extend(external_factors.keys())
        
        X = df[feature_cols].fillna(0)
        y = df['Market_Size_Million_Units']
        
        # Train model
        X_scaled = self.scaler.fit_transform(X)
        self.rf_model.fit(X_scaled, y)
        
        # Generate predictions for next 5 years
        future_predictions = []
        last_index = len(df)
        
        for i in range(5):
            future_features = [
                last_index + i + 1,  # Year_Index
                0.35,  # Assumed growth rate
                0.08,  # Assumed subsidy impact
                (last_index + i + 1) / (len(df) + 5)  # Market maturity
            ]
            
            if external_factors:
                # Use last known values for external factors
                for factor in external_factors.keys():
                    future_features.append(df[factor].iloc[-1])
            
            future_X = np.array(future_features).reshape(1, -1)
            future_X_scaled = self.scaler.transform(future_X)
            prediction = self.rf_model.predict(future_X_scaled)[0]
            future_predictions.append(max(0, prediction))
        
        # Model performance metrics
        y_pred = self.rf_model.predict(X_scaled)
        mae = mean_absolute_error(y, y_pred)
        r2 = r2_score(y, y_pred)
        
        return {
            'predictions': future_predictions,
            'model_performance': {'mae': mae, 'r2_score': r2},
            'feature_importance': dict(zip(feature_cols, self.rf_model.feature_importances_))
        }
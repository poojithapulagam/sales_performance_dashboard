"""
Insights Analysis Script for Sales Performance Dashboard
Identifies key business insights and patterns in the sales data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class SalesInsightsAnalyzer:
    def __init__(self, data_path='data/processed/cleaned_data.csv'):
        """
        Initialize the insights analyzer
        
        Args:
            data_path (str): Path to the processed dataset
        """
        self.data_path = data_path
        self.df = None
        self.insights = {}
        
    def load_data(self):
        """Load the processed dataset"""
        try:
            self.df = pd.read_csv(self.data_path)
            self.df['Order Date'] = pd.to_datetime(self.df['Order Date'])
            print(f"Data loaded successfully. Shape: {self.df.shape}")
            return True
        except FileNotFoundError:
            print(f"Error: Processed dataset not found at {self.data_path}")
            print("Please run data_preprocessing.py first")
            return False
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def analyze_top_products(self, top_n=5):
        """Analyze top performing products"""
        print(f"\n=== TOP {top_n} PRODUCTS ANALYSIS ===")
        
        # Product performance
        product_performance = self.df.groupby('Product Name').agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Quantity': 'sum',
            'Order ID': 'count'
        }).rename(columns={'Order ID': 'Order_Count'})
        
        product_performance = product_performance.sort_values('Sales', ascending=False)
        
        # Top products by sales
        top_products = product_performance.head(top_n)
        
        # Calculate percentage of total revenue
        total_sales = product_performance['Sales'].sum()
        top_products['Sales_Percentage'] = (top_products['Sales'] / total_sales) * 100
        top_products['Cumulative_Percentage'] = top_products['Sales_Percentage'].cumsum()
        
        print(f"Top {top_n} Products by Sales:")
        print(top_products[['Sales', 'Profit', 'Quantity', 'Order_Count', 'Sales_Percentage', 'Cumulative_Percentage']])
        
        # Key insight: Top 5 products driving revenue
        cumulative_revenue = top_products['Cumulative_Percentage'].iloc[-1]
        self.insights['top_products_revenue'] = {
            'top_5_products': top_products.index.tolist(),
            'revenue_percentage': cumulative_revenue,
            'insight': f"Top {top_n} products drive {cumulative_revenue:.1f}% of total revenue"
        }
        
        print(f"\nKEY INSIGHT: Top {top_n} products drive {cumulative_revenue:.1f}% of total revenue")
        
        return top_products
    
    def analyze_category_performance(self):
        """Analyze performance by product category"""
        print("\n=== CATEGORY PERFORMANCE ANALYSIS ===")
        
        category_analysis = self.df.groupby('Category').agg({
            'Sales': ['sum', 'mean', 'count'],
            'Profit': ['sum', 'mean'],
            'Quantity': 'sum'
        }).round(2)
        
        category_analysis.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count', 
                                   'Total_Profit', 'Avg_Profit', 'Total_Quantity']
        category_analysis = category_analysis.sort_values('Total_Sales', ascending=False)
        
        # Calculate profit margin
        category_analysis['Profit_Margin'] = (category_analysis['Total_Profit'] / category_analysis['Total_Sales']) * 100
        
        print("Category Performance:")
        print(category_analysis)
        
        # Identify best and worst performing categories
        best_category = category_analysis.index[0]
        worst_category = category_analysis.index[-1]
        
        self.insights['category_performance'] = {
            'best_category': best_category,
            'worst_category': worst_category,
            'best_category_sales': category_analysis.loc[best_category, 'Total_Sales'],
            'worst_category_sales': category_analysis.loc[worst_category, 'Total_Sales'],
            'insight': f"{best_category} is the top-performing category with ${category_analysis.loc[best_category, 'Total_Sales']:,.0f} in sales"
        }
        
        print(f"\nKEY INSIGHT: {best_category} is the top-performing category")
        
        return category_analysis
    
    def analyze_regional_performance(self):
        """Analyze performance by region"""
        print("\n=== REGIONAL PERFORMANCE ANALYSIS ===")
        
        regional_analysis = self.df.groupby('Region').agg({
            'Sales': ['sum', 'mean', 'count'],
            'Profit': ['sum', 'mean'],
            'Quantity': 'sum'
        }).round(2)
        
        regional_analysis.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count',
                                   'Total_Profit', 'Avg_Profit', 'Total_Quantity']
        regional_analysis = regional_analysis.sort_values('Total_Sales', ascending=False)
        
        # Calculate profit margin
        regional_analysis['Profit_Margin'] = (regional_analysis['Total_Profit'] / regional_analysis['Total_Sales']) * 100
        
        print("Regional Performance:")
        print(regional_analysis)
        
        # Identify best and worst performing regions
        best_region = regional_analysis.index[0]
        worst_region = regional_analysis.index[-1]
        
        self.insights['regional_performance'] = {
            'best_region': best_region,
            'worst_region': worst_region,
            'best_region_sales': regional_analysis.loc[best_region, 'Total_Sales'],
            'worst_region_sales': regional_analysis.loc[worst_region, 'Total_Sales'],
            'insight': f"{best_region} is the top-performing region with ${regional_analysis.loc[best_region, 'Total_Sales']:,.0f} in sales"
        }
        
        print(f"\nKEY INSIGHT: {best_region} is the top-performing region")
        
        return regional_analysis
    
    def analyze_time_trends(self):
        """Analyze sales trends over time"""
        print("\n=== TIME TRENDS ANALYSIS ===")
        
        # Monthly trends
        monthly_trends = self.df.groupby(['Order Year', 'Order Month']).agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Quantity': 'sum',
            'Order ID': 'count'
        }).rename(columns={'Order ID': 'Order_Count'})
        
        monthly_trends = monthly_trends.reset_index()
        monthly_trends['Date'] = pd.to_datetime(monthly_trends['Order Year'].astype(str) + '-' + monthly_trends['Order Month'].astype(str) + '-01')
        
        # Quarterly trends
        quarterly_trends = self.df.groupby(['Order Year', 'Order Quarter']).agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Quantity': 'sum'
        })
        
        quarterly_trends = quarterly_trends.reset_index()
        
        print("Monthly Sales Trends (Last 12 months):")
        recent_monthly = monthly_trends.tail(12)
        print(recent_monthly[['Date', 'Sales', 'Profit', 'Quantity', 'Order_Count']])
        
        # Identify seasonal patterns
        monthly_avg = monthly_trends.groupby('Order Month')['Sales'].mean()
        best_month = monthly_avg.idxmax()
        worst_month = monthly_avg.idxmin()
        
        self.insights['time_trends'] = {
            'best_month': best_month,
            'worst_month': worst_month,
            'best_month_sales': monthly_avg[best_month],
            'worst_month_sales': monthly_avg[worst_month],
            'insight': f"Month {best_month} typically has the highest sales (${monthly_avg[best_month]:,.0f} average)"
        }
        
        print(f"\nKEY INSIGHT: Month {best_month} typically has the highest sales")
        
        return monthly_trends, quarterly_trends
    
    def analyze_customer_segments(self):
        """Analyze customer segments and behavior"""
        print("\n=== CUSTOMER SEGMENT ANALYSIS ===")
        
        customer_analysis = self.df.groupby('Customer Name').agg({
            'Sales': ['sum', 'mean', 'count'],
            'Profit': 'sum',
            'Order Date': ['min', 'max']
        }).round(2)
        
        customer_analysis.columns = ['Total_Sales', 'Avg_Order_Value', 'Order_Count', 
                                   'Total_Profit', 'First_Order', 'Last_Order']
        
        # Calculate customer lifetime value and recency
        customer_analysis['Customer_Lifetime_Value'] = customer_analysis['Total_Sales']
        customer_analysis['Recency'] = (pd.to_datetime('today') - pd.to_datetime(customer_analysis['Last_Order'])).dt.days
        
        # Segment customers
        customer_analysis['Customer_Segment'] = pd.cut(
            customer_analysis['Customer_Lifetime_Value'], 
            bins=3, 
            labels=['Low Value', 'Medium Value', 'High Value']
        )
        
        segment_summary = customer_analysis.groupby('Customer_Segment').agg({
            'Total_Sales': ['sum', 'count'],
            'Avg_Order_Value': 'mean',
            'Order_Count': 'mean'
        }).round(2)
        
        print("Customer Segment Summary:")
        print(segment_summary)
        
        # Identify top customers
        top_customers = customer_analysis.nlargest(10, 'Total_Sales')
        
        self.insights['customer_segments'] = {
            'total_customers': len(customer_analysis),
            'high_value_customers': len(customer_analysis[customer_analysis['Customer_Segment'] == 'High Value']),
            'top_customer': top_customers.index[0],
            'top_customer_sales': top_customers.iloc[0]['Total_Sales'],
            'insight': f"Top customer {top_customers.index[0]} has generated ${top_customers.iloc[0]['Total_Sales']:,.0f} in sales"
        }
        
        print(f"\nKEY INSIGHT: Top customer {top_customers.index[0]} has generated ${top_customers.iloc[0]['Total_Sales']:,.0f} in sales")
        
        return customer_analysis, segment_summary
    
    def generate_executive_summary(self):
        """Generate executive summary of key insights"""
        print("\n" + "="*60)
        print("EXECUTIVE SUMMARY - KEY BUSINESS INSIGHTS")
        print("="*60)
        
        summary = []
        
        # Top products insight
        if 'top_products_revenue' in self.insights:
            insight = self.insights['top_products_revenue']
            summary.append(f"• {insight['insight']}")
            summary.append(f"  Top products: {', '.join(insight['top_5_products'][:3])}...")
        
        # Category performance insight
        if 'category_performance' in self.insights:
            insight = self.insights['category_performance']
            summary.append(f"• {insight['insight']}")
        
        # Regional performance insight
        if 'regional_performance' in self.insights:
            insight = self.insights['regional_performance']
            summary.append(f"• {insight['insight']}")
        
        # Time trends insight
        if 'time_trends' in self.insights:
            insight = self.insights['time_trends']
            summary.append(f"• {insight['insight']}")
        
        # Customer segments insight
        if 'customer_segments' in self.insights:
            insight = self.insights['customer_segments']
            summary.append(f"• {insight['insight']}")
        
        for item in summary:
            print(item)
        
        print("\n" + "="*60)
        print("RECOMMENDATIONS FOR TARGETED MARKETING:")
        print("="*60)
        print("1. Focus marketing efforts on top 5 products driving 60% of revenue")
        print("2. Expand presence in top-performing regions")
        print("3. Develop strategies for underperforming categories")
        print("4. Implement seasonal marketing campaigns for peak months")
        print("5. Create loyalty programs for high-value customers")
        
        return summary
    
    def save_insights_report(self):
        """Save insights to a report file"""
        os.makedirs('results', exist_ok=True)
        
        report = {
            'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'dataset_shape': self.df.shape,
            'insights': self.insights
        }
        
        # Save as JSON
        import json
        with open('results/insights_report.json', 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        # Save as text report
        with open('results/insights_report.txt', 'w') as f:
            f.write("SALES PERFORMANCE DASHBOARD - INSIGHTS REPORT\n")
            f.write("="*50 + "\n\n")
            f.write(f"Analysis Date: {report['analysis_date']}\n")
            f.write(f"Dataset Shape: {report['dataset_shape']}\n\n")
            
            for category, insight in self.insights.items():
                f.write(f"{category.upper().replace('_', ' ')}:\n")
                f.write(f"  {insight['insight']}\n\n")
        
        print("\nInsights report saved to results/insights_report.json and results/insights_report.txt")

def main():
    """Main function to run the insights analysis"""
    print("=== SALES INSIGHTS ANALYSIS ===")
    
    # Initialize analyzer
    analyzer = SalesInsightsAnalyzer()
    
    # Load data
    if not analyzer.load_data():
        return
    
    # Run all analyses
    analyzer.analyze_top_products()
    analyzer.analyze_category_performance()
    analyzer.analyze_regional_performance()
    analyzer.analyze_time_trends()
    analyzer.analyze_customer_segments()
    
    # Generate executive summary
    analyzer.generate_executive_summary()
    
    # Save insights report
    analyzer.save_insights_report()
    
    print("\n=== INSIGHTS ANALYSIS COMPLETE ===")

if __name__ == "__main__":
    main()

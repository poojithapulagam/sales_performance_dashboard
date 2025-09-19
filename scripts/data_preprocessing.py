"""
Data Preprocessing Script for Sales Performance Dashboard
Processes the Superstore dataset for analysis and visualization
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class SalesDataProcessor:
    def __init__(self, data_path='data/Sample - Superstore.csv'):
        """
        Initialize the data processor
        
        Args:
            data_path (str): Path to the Superstore dataset
        """
        self.data_path = data_path
        self.df = None
        self.processed_df = None
        
    def load_data(self):
        """Load the Superstore dataset"""
        try:
            # Try different encodings
            encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
            for encoding in encodings:
                try:
                    self.df = pd.read_csv(self.data_path, encoding=encoding)
                    print(f"Data loaded successfully with {encoding} encoding. Shape: {self.df.shape}")
                    return True
                except UnicodeDecodeError:
                    continue
            
            # If all encodings fail, try with error handling
            self.df = pd.read_csv(self.data_path, encoding='utf-8', errors='ignore')
            print(f"Data loaded with error handling. Shape: {self.df.shape}")
            return True
            
        except FileNotFoundError:
            print(f"Error: Dataset not found at {self.data_path}")
            print("Please download the Superstore dataset from Kaggle and place it in the data/ folder")
            return False
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def explore_data(self):
        """Perform initial data exploration"""
        if self.df is None:
            print("No data loaded. Please load data first.")
            return
        
        print("=== DATA EXPLORATION ===")
        print(f"Dataset Shape: {self.df.shape}")
        print(f"\nColumns: {list(self.df.columns)}")
        print(f"\nData Types:\n{self.df.dtypes}")
        print(f"\nMissing Values:\n{self.df.isnull().sum()}")
        print(f"\nFirst 5 rows:\n{self.df.head()}")
        
        # Basic statistics
        print(f"\nBasic Statistics for Numeric Columns:")
        print(self.df.describe())
        
        return self.df.info()
    
    def clean_data(self):
        """Clean and preprocess the data"""
        if self.df is None:
            print("No data loaded. Please load data first.")
            return None
        
        print("\n=== DATA CLEANING ===")
        self.processed_df = self.df.copy()
        
        # Convert date columns
        if 'Order Date' in self.processed_df.columns:
            self.processed_df['Order Date'] = pd.to_datetime(self.processed_df['Order Date'])
        if 'Ship Date' in self.processed_df.columns:
            self.processed_df['Ship Date'] = pd.to_datetime(self.processed_df['Ship Date'])
        
        # Extract time-based features
        if 'Order Date' in self.processed_df.columns:
            self.processed_df['Order Year'] = self.processed_df['Order Date'].dt.year
            self.processed_df['Order Month'] = self.processed_df['Order Date'].dt.month
            self.processed_df['Order Quarter'] = self.processed_df['Order Date'].dt.quarter
            self.processed_df['Order Day'] = self.processed_df['Order Date'].dt.day_name()
        
        # Calculate additional metrics
        if 'Sales' in self.processed_df.columns and 'Quantity' in self.processed_df.columns:
            self.processed_df['Unit Price'] = self.processed_df['Sales'] / self.processed_df['Quantity']
        
        # Handle missing values
        missing_before = self.processed_df.isnull().sum().sum()
        self.processed_df = self.processed_df.dropna()
        missing_after = self.processed_df.isnull().sum().sum()
        
        print(f"Missing values before cleaning: {missing_before}")
        print(f"Missing values after cleaning: {missing_after}")
        print(f"Rows removed: {len(self.df) - len(self.processed_df)}")
        
        # Remove duplicates
        duplicates_before = self.processed_df.duplicated().sum()
        self.processed_df = self.processed_df.drop_duplicates()
        duplicates_after = self.processed_df.duplicated().sum()
        
        print(f"Duplicates before cleaning: {duplicates_before}")
        print(f"Duplicates after cleaning: {duplicates_after}")
        
        print(f"Final dataset shape: {self.processed_df.shape}")
        
        return self.processed_df
    
    def create_aggregated_datasets(self):
        """Create aggregated datasets for different analysis levels"""
        if self.processed_df is None:
            print("No processed data available. Please clean data first.")
            return None
        
        print("\n=== CREATING AGGREGATED DATASETS ===")
        
        # Product-level aggregation
        product_metrics = self.processed_df.groupby(['Product Name', 'Category', 'Sub-Category']).agg({
            'Sales': ['sum', 'mean', 'count'],
            'Quantity': ['sum', 'mean'],
            'Profit': ['sum', 'mean'],
            'Unit Price': 'mean'
        }).round(2)
        
        product_metrics.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count', 
                                 'Total_Quantity', 'Avg_Quantity', 'Total_Profit', 
                                 'Avg_Profit', 'Avg_Unit_Price']
        product_metrics = product_metrics.reset_index()
        
        # Category-level aggregation
        category_metrics = self.processed_df.groupby('Category').agg({
            'Sales': ['sum', 'mean', 'count'],
            'Quantity': ['sum', 'mean'],
            'Profit': ['sum', 'mean']
        }).round(2)
        
        category_metrics.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count',
                                  'Total_Quantity', 'Avg_Quantity', 'Total_Profit', 'Avg_Profit']
        category_metrics = category_metrics.reset_index()
        
        # Regional aggregation
        regional_metrics = self.processed_df.groupby(['Region', 'State']).agg({
            'Sales': ['sum', 'mean', 'count'],
            'Quantity': ['sum', 'mean'],
            'Profit': ['sum', 'mean']
        }).round(2)
        
        regional_metrics.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count',
                                  'Total_Quantity', 'Avg_Quantity', 'Total_Profit', 'Avg_Profit']
        regional_metrics = regional_metrics.reset_index()
        
        # Time-based aggregation
        time_metrics = self.processed_df.groupby(['Order Year', 'Order Quarter', 'Order Month']).agg({
            'Sales': ['sum', 'mean', 'count'],
            'Quantity': ['sum', 'mean'],
            'Profit': ['sum', 'mean']
        }).round(2)
        
        time_metrics.columns = ['Total_Sales', 'Avg_Sales', 'Order_Count',
                              'Total_Quantity', 'Avg_Quantity', 'Total_Profit', 'Avg_Profit']
        time_metrics = time_metrics.reset_index()
        
        # Save aggregated datasets
        os.makedirs('data/processed', exist_ok=True)
        
        product_metrics.to_csv('data/processed/product_metrics.csv', index=False)
        category_metrics.to_csv('data/processed/category_metrics.csv', index=False)
        regional_metrics.to_csv('data/processed/regional_metrics.csv', index=False)
        time_metrics.to_csv('data/processed/time_metrics.csv', index=False)
        self.processed_df.to_csv('data/processed/cleaned_data.csv', index=False)
        
        print("Aggregated datasets created and saved:")
        print("- data/processed/product_metrics.csv")
        print("- data/processed/category_metrics.csv")
        print("- data/processed/regional_metrics.csv")
        print("- data/processed/time_metrics.csv")
        print("- data/processed/cleaned_data.csv")
        
        return {
            'product_metrics': product_metrics,
            'category_metrics': category_metrics,
            'regional_metrics': regional_metrics,
            'time_metrics': time_metrics
        }
    
    def generate_summary_stats(self):
        """Generate summary statistics for the dataset"""
        if self.processed_df is None:
            print("No processed data available.")
            return None
        
        print("\n=== SUMMARY STATISTICS ===")
        
        summary = {
            'total_orders': len(self.processed_df),
            'total_sales': self.processed_df['Sales'].sum(),
            'total_profit': self.processed_df['Profit'].sum(),
            'total_quantity': self.processed_df['Quantity'].sum(),
            'unique_products': self.processed_df['Product Name'].nunique(),
            'unique_customers': self.processed_df['Customer Name'].nunique(),
            'unique_categories': self.processed_df['Category'].nunique(),
            'unique_regions': self.processed_df['Region'].nunique(),
            'date_range': f"{self.processed_df['Order Date'].min()} to {self.processed_df['Order Date'].max()}",
            'avg_order_value': self.processed_df['Sales'].mean(),
            'profit_margin': (self.processed_df['Profit'].sum() / self.processed_df['Sales'].sum()) * 100
        }
        
        print(f"Total Orders: {summary['total_orders']:,}")
        print(f"Total Sales: ${summary['total_sales']:,.2f}")
        print(f"Total Profit: ${summary['total_profit']:,.2f}")
        print(f"Total Quantity Sold: {summary['total_quantity']:,}")
        print(f"Unique Products: {summary['unique_products']:,}")
        print(f"Unique Customers: {summary['unique_customers']:,}")
        print(f"Categories: {summary['unique_categories']}")
        print(f"Regions: {summary['unique_regions']}")
        print(f"Date Range: {summary['date_range']}")
        print(f"Average Order Value: ${summary['avg_order_value']:.2f}")
        print(f"Profit Margin: {summary['profit_margin']:.2f}%")
        
        return summary

def main():
    """Main function to run the data preprocessing pipeline"""
    print("=== SALES DATA PREPROCESSING PIPELINE ===")
    
    # Initialize processor
    processor = SalesDataProcessor()
    
    # Load data
    if not processor.load_data():
        return
    
    # Explore data
    processor.explore_data()
    
    # Clean data
    processor.clean_data()
    
    # Create aggregated datasets
    processor.create_aggregated_datasets()
    
    # Generate summary statistics
    processor.generate_summary_stats()
    
    print("\n=== PREPROCESSING COMPLETE ===")
    print("Data is ready for analysis and visualization!")

if __name__ == "__main__":
    main()

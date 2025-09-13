import pandas as pd
import numpy as np
from openpyxl import Workbook
import os

def main():
    """Main function to run sales data analysis"""
    
    # Print library versions
    print("📊 Starting Sales Data Analysis")
    print("=" * 50)
    print(f"✅ Pandas version: {pd.__version__}")
    print(f"✅ Numpy version: {np.__version__}")
    print("=" * 50)
    
    # Define file paths (update these to match your actual file locations)
    json_file_path = r"C:\Users\Marshal Work\OneDrive\Desktop\Projects\Sales data analysis\sales_dataset_10000_records.json"
    csv_file_path = r"C:\Users\Marshal Work\OneDrive\Desktop\Projects\Sales data analysis\sales_data.csv"  # Fixed extension
    output_file_path = "cleaned_sales_data.xlsx"
    
    # Try to load data from JSON first, then CSV if JSON fails
    df = load_data(json_file_path, csv_file_path)
    
    if df is not None:
        # Perform data analysis
        analyze_data(df)
        
        # Clean and export data
        clean_and_export(df, output_file_path)
    else:
        print("❌ Could not load any data files. Please check your file paths.")

def load_data(json_path, csv_path):
    """Load data from JSON or CSV file"""
    df = None
    
    # Try loading JSON first
    try:
        if os.path.exists(json_path):
            print(f"📁 Loading JSON file: {json_path}")
            df = pd.read_json(json_path)
            print("✅ JSON file loaded successfully!")
        else:
            print(f"⚠️  JSON file not found: {json_path}")
    except Exception as e:
        print(f"❌ Error loading JSON file: {e}")
    
    # If JSON failed, try CSV
    if df is None:
        try:
            if os.path.exists(csv_path):
                print(f"📁 Loading CSV file: {csv_path}")
                df = pd.read_csv(csv_path)
                print("✅ CSV file loaded successfully!")
            else:
                print(f"⚠️  CSV file not found: {csv_path}")
        except Exception as e:
            print(f"❌ Error loading CSV file: {e}")
    
    return df

def analyze_data(df):
    """Perform comprehensive data analysis"""
    print("\n🔍 DATA EXPLORATION")
    print("=" * 50)
    
    # Dataset shape
    print(f"📊 Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    # Show first 5 rows
    print("\n📋 First 5 rows:")
    print(df.head())
    
    # Dataset info
    print("\n📊 Dataset Info:")
    print(df.info())
    
    # Check for missing values
    print("\n❌ Missing Values:")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0] if missing_values.sum() > 0 else "No missing values found! ✅")
    
    # Basic statistics
    print("\n📈 Statistical Summary:")
    print(df.describe(include="all"))
    
    # Additional analysis if specific columns exist
    analyze_sales_specific(df)

def analyze_sales_specific(df):
    """Perform sales-specific analysis if relevant columns exist"""
    print("\n💰 SALES-SPECIFIC ANALYSIS")
    print("=" * 50)
    
    # Check for common sales columns
    sales_columns = ['Sales', 'Revenue', 'Amount', 'Total', 'Price']
    product_columns = ['Product', 'Product_Name', 'Item', 'Product_Category']
    
    sales_col = None
    product_col = None
    
    # Find sales column
    for col in sales_columns:
        if col in df.columns:
            sales_col = col
            break
    
    # Find product column
    for col in product_columns:
        if col in df.columns:
            product_col = col
            break
    
    # Perform analysis if columns found
    if sales_col:
        print(f"📊 Total Revenue ({sales_col}): ${df[sales_col].sum():,.2f}")
        print(f"📊 Average Sale: ${df[sales_col].mean():.2f}")
        print(f"📊 Median Sale: ${df[sales_col].median():.2f}")
        print(f"📊 Highest Sale: ${df[sales_col].max():,.2f}")
        print(f"📊 Lowest Sale: ${df[sales_col].min():.2f}")
    
    if product_col:
        print(f"\n🏆 Top 10 Products by Frequency ({product_col}):")
        top_products = df[product_col].value_counts().head(10)
        for i, (product, count) in enumerate(top_products.items(), 1):
            print(f"  {i:2d}. {product}: {count} sales")
    
    # If both columns exist, show top products by revenue
    if sales_col and product_col:
        print(f"\n💎 Top 10 Products by Revenue:")
        revenue_by_product = df.groupby(product_col)[sales_col].sum().sort_values(ascending=False).head(10)
        for i, (product, revenue) in enumerate(revenue_by_product.items(), 1):
            print(f"  {i:2d}. {product}: ${revenue:,.2f}")

def clean_and_export(df, output_path):
    """Clean data and export to Excel"""
    print("\n🧹 DATA CLEANING & EXPORT")
    print("=" * 50)
    
    initial_rows = len(df)
    print(f"📊 Initial rows: {initial_rows}")
    
    # Remove rows with missing values
    df_cleaned = df.dropna()
    final_rows = len(df_cleaned)
    removed_rows = initial_rows - final_rows
    
    print(f"🗑️  Removed {removed_rows} rows with missing values")
    print(f"✅ Final dataset: {final_rows} rows")
    
    # Export to Excel
    try:
        df_cleaned.to_excel(output_path, index=False)
        print(f"💾 Data exported successfully to: {output_path}")
    except Exception as e:
        print(f"❌ Error exporting to Excel: {e}")
        
        # Try exporting to CSV as fallback
        try:
            csv_output = output_path.replace('.xlsx', '.csv')
            df_cleaned.to_csv(csv_output, index=False)
            print(f"💾 Data exported to CSV instead: {csv_output}")
        except Exception as e2:
            print(f"❌ Error exporting to CSV: {e2}")

if __name__ == "__main__":
    main()
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def advanced_sales_analysis():
    """Comprehensive sales data analysis with visualizations"""
    
    # Load your cleaned data
    try:
        df = pd.read_excel("cleaned_sales_data.xlsx")
        print("✅ Loaded cleaned sales data successfully!")
    except:
        print("❌ Could not find cleaned_sales_data.xlsx")
        print("🔄 Trying to load original data...")
        try:
            df = pd.read_json(r"C:\Users\Marshal Work\OneDrive\Desktop\Projects\Sales data analysis\sales_dataset_10000_records.json")
            print("✅ Loaded original JSON data!")
        except:
            print("❌ Could not load data. Please check file paths.")
            return None
    
    print(f"📊 Dataset loaded: {df.shape[0]} rows × {df.shape[1]} columns")
    print("Available columns:", list(df.columns))
    
    # Set up the plotting style
    plt.style.use('default')
    sns.set_palette("husl")
    
    # Create a comprehensive analysis
    create_sales_dashboard(df)
    
    # Perform advanced analysis
    perform_advanced_analysis(df)
    
    return df

def create_sales_dashboard(df):
    """Create a comprehensive sales dashboard"""
    
    # Detect sales and other important columns
    potential_sales_cols = [col for col in df.columns if any(keyword in col.lower() 
                           for keyword in ['sales', 'revenue', 'amount', 'total', 'price'])]
    product_cols = [col for col in df.columns if any(keyword in col.lower() 
                   for keyword in ['product', 'item', 'category'])]
    date_cols = [col for col in df.columns if any(keyword in col.lower() 
                for keyword in ['date', 'time', 'day', 'month'])]
    
    # Filter sales columns to only numeric ones
    sales_cols = []
    for col in potential_sales_cols:
        try:
            # Check if column can be converted to numeric
            pd.to_numeric(df[col], errors='raise')
            sales_cols.append(col)
        except:
            continue
    
    print("\n🎯 DETECTED COLUMNS:")
    print(f"Numeric sales columns: {sales_cols}")
    print(f"Product columns: {product_cols}")
    print(f"Date columns: {date_cols}")
    
    # Use the first available numeric sales column, prefer exact match 'Sales'
    if 'Sales' in sales_cols:
        sales_col = 'Sales'
    elif sales_cols:
        sales_col = sales_cols[0]
    else:
        sales_col = None
        
    product_col = product_cols[0] if product_cols else None
    date_col = date_cols[0] if date_cols else None
    
    if not sales_col:
        print("⚠️  No sales column detected. Using first numeric column.")
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        sales_col = numeric_cols[0] if len(numeric_cols) > 0 else None
    
    if not sales_col:
        print("❌ Cannot proceed without a sales column")
        return
    
    # Create figure with subplots
    fig = plt.figure(figsize=(20, 15))
    fig.suptitle('📊 COMPREHENSIVE SALES ANALYSIS DASHBOARD', fontsize=20, fontweight='bold')
    
    # 1. Sales Distribution Histogram
    plt.subplot(3, 3, 1)
    plt.hist(df[sales_col], bins=50, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title('📈 Sales Distribution', fontsize=14, fontweight='bold')
    plt.xlabel(f'{sales_col} ($)')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    
    # 2. Box Plot for Sales
    plt.subplot(3, 3, 2)
    # Remove any non-numeric data before plotting
    clean_sales_data = df[sales_col].dropna()
    plt.boxplot(clean_sales_data)
    plt.title('📦 Sales Box Plot (Outliers)', fontsize=14, fontweight='bold')
    plt.ylabel(f'{sales_col} ($)')
    plt.grid(True, alpha=0.3)
    
    # 3. Top Products (if product column exists)
    if product_col:
        plt.subplot(3, 3, 3)
        top_products = df[product_col].value_counts().head(10)
        top_products.plot(kind='bar', color='lightcoral')
        plt.title('🏆 Top 10 Products by Frequency', fontsize=14, fontweight='bold')
        plt.xlabel('Products')
        plt.ylabel('Count')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
    
    # 4. Revenue by Product (if product column exists)
    if product_col:
        plt.subplot(3, 3, 4)
        revenue_by_product = df.groupby(product_col)[sales_col].sum().sort_values(ascending=False).head(10)
        revenue_by_product.plot(kind='bar', color='lightgreen')
        plt.title('💰 Top 10 Products by Revenue', fontsize=14, fontweight='bold')
        plt.xlabel('Products')
        plt.ylabel(f'Revenue ({sales_col})')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
    
    # 5. Sales over Time (if date column exists)
    if date_col:
        try:
            plt.subplot(3, 3, 5)
            df[date_col] = pd.to_datetime(df[date_col])
            daily_sales = df.groupby(df[date_col].dt.date)[sales_col].sum()
            daily_sales.plot(color='purple', linewidth=2)
            plt.title('📅 Sales Trend Over Time', fontsize=14, fontweight='bold')
            plt.xlabel('Date')
            plt.ylabel(f'Daily {sales_col} ($)')
            plt.xticks(rotation=45)
            plt.grid(True, alpha=0.3)
        except:
            print("⚠️  Could not parse date column for time series")
    
    # 6. Sales Percentiles
    plt.subplot(3, 3, 6)
    percentiles = [10, 25, 50, 75, 90, 95, 99]
    values = [np.percentile(df[sales_col], p) for p in percentiles]
    plt.bar(range(len(percentiles)), values, color='orange', alpha=0.7)
    plt.title('📊 Sales Percentiles', fontsize=14, fontweight='bold')
    plt.xlabel('Percentile')
    plt.ylabel(f'{sales_col} ($)')
    plt.xticks(range(len(percentiles)), [f'{p}%' for p in percentiles])
    plt.grid(True, alpha=0.3)
    
    # 7. Monthly Sales (if date column exists)
    if date_col:
        try:
            plt.subplot(3, 3, 7)
            monthly_sales = df.groupby(df[date_col].dt.month)[sales_col].sum()
            monthly_sales.plot(kind='bar', color='teal', alpha=0.7)
            plt.title('📅 Sales by Month', fontsize=14, fontweight='bold')
            plt.xlabel('Month')
            plt.ylabel(f'Monthly {sales_col} ($)')
            month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            plt.xticks(range(len(monthly_sales)), 
                      [month_names[i-1] for i in monthly_sales.index], rotation=45)
            plt.grid(True, alpha=0.3)
        except:
            pass
    
    # 8. Correlation Heatmap
    plt.subplot(3, 3, 8)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 1:
        corr_matrix = df[numeric_cols].corr()
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
                   square=True, fmt='.2f')
        plt.title('🔥 Correlation Heatmap', fontsize=14, fontweight='bold')
    
    # 9. Sales Categories
    plt.subplot(3, 3, 9)
    # Create sales categories
    df['Sales_Category'] = pd.cut(df[sales_col], 
                                 bins=[0, 100, 500, 1000, 5000, float('inf')],
                                 labels=['Low ($0-100)', 'Medium ($100-500)', 
                                        'High ($500-1K)', 'Premium ($1K-5K)', 'Luxury ($5K+)'])
    
    category_counts = df['Sales_Category'].value_counts()
    plt.pie(category_counts.values, labels=category_counts.index, autopct='%1.1f%%', startangle=90)
    plt.title('🎯 Sales Categories Distribution', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.show()
    
    # Save the dashboard
    fig.savefig('sales_dashboard.png', dpi=300, bbox_inches='tight')
    print("💾 Dashboard saved as 'sales_dashboard.png'")

def perform_advanced_analysis(df):
    """Perform advanced statistical analysis"""
    
    print("\n" + "="*60)
    print("🔬 ADVANCED STATISTICAL ANALYSIS")
    print("="*60)
    
    # Detect sales column - prefer numeric 'Sales' column
    potential_sales_cols = [col for col in df.columns if any(keyword in col.lower() 
                           for keyword in ['sales', 'revenue', 'amount', 'total', 'price'])]
    
    # Filter to numeric columns only
    sales_col = None
    if 'Sales' in df.columns and pd.api.types.is_numeric_dtype(df['Sales']):
        sales_col = 'Sales'
    else:
        for col in potential_sales_cols:
            if pd.api.types.is_numeric_dtype(df[col]):
                sales_col = col
                break
    
    if sales_col is None:
        sales_col = df.select_dtypes(include=[np.number]).columns[0]
    
    # 1. Sales Statistics
    print(f"\n📊 DETAILED {sales_col.upper()} STATISTICS:")
    print("-" * 40)
    sales_stats = df[sales_col].describe()
    print(f"Count: {sales_stats['count']:,.0f}")
    print(f"Mean: ${sales_stats['mean']:,.2f}")
    print(f"Median: ${sales_stats['50%']:,.2f}")
    mode_val = df[sales_col].mode()
    print(f"Mode: ${mode_val.iloc[0] if len(mode_val) > 0 else 0:,.2f}")
    print(f"Standard Deviation: ${sales_stats['std']:,.2f}")
    print(f"Variance: ${df[sales_col].var():,.2f}")
    print(f"Range: ${sales_stats['max'] - sales_stats['min']:,.2f}")
    print(f"IQR: ${sales_stats['75%'] - sales_stats['25%']:,.2f}")
    
    # 2. Percentile Analysis
    print(f"\n📈 PERCENTILE BREAKDOWN:")
    print("-" * 40)
    percentiles = [5, 10, 25, 50, 75, 90, 95, 99]
    for p in percentiles:
        value = np.percentile(df[sales_col], p)
        print(f"{p:2d}th percentile: ${value:8,.2f}")
    
    # 3. Outlier Analysis
    print(f"\n🎯 OUTLIER ANALYSIS:")
    print("-" * 40)
    Q1 = df[sales_col].quantile(0.25)
    Q3 = df[sales_col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[sales_col] < lower_bound) | (df[sales_col] > upper_bound)]
    print(f"Outliers detected: {len(outliers)} ({len(outliers)/len(df)*100:.1f}%)")
    print(f"Lower bound: ${lower_bound:.2f}")
    print(f"Upper bound: ${upper_bound:.2f}")
    
    if len(outliers) > 0:
        print(f"Highest outlier: ${outliers[sales_col].max():,.2f}")
        print(f"Lowest outlier: ${outliers[sales_col].min():,.2f}")
    
    # 4. Business Segments
    print(f"\n💼 BUSINESS SEGMENT ANALYSIS:")
    print("-" * 40)
    df['Sales_Segment'] = pd.cut(df[sales_col], 
                                bins=[0, 100, 500, 1000, 5000, float('inf')],
                                labels=['Budget', 'Standard', 'Premium', 'Luxury', 'Enterprise'])
    
    segment_analysis = df.groupby('Sales_Segment')[sales_col].agg(['count', 'sum', 'mean'])
    segment_analysis.columns = ['Transactions', 'Total_Revenue', 'Avg_Sale']
    segment_analysis['Revenue_Share'] = (segment_analysis['Total_Revenue'] / 
                                       segment_analysis['Total_Revenue'].sum() * 100)
    
    print(segment_analysis.round(2))
    
    # 5. Product Analysis (if available)
    product_cols = [col for col in df.columns if any(keyword in col.lower() 
                   for keyword in ['product', 'item', 'category'])]
    
    if product_cols:
        product_col = product_cols[0]
        print(f"\n🏆 TOP PERFORMING PRODUCTS:")
        print("-" * 40)
        
        product_performance = df.groupby(product_col).agg({
            sales_col: ['count', 'sum', 'mean', 'std']
        }).round(2)
        
        product_performance.columns = ['Transactions', 'Total_Revenue', 'Avg_Sale', 'StdDev']
        product_performance = product_performance.sort_values('Total_Revenue', ascending=False)
        
        print("Top 10 Products by Revenue:")
        print(product_performance.head(10))
    
    # 6. Recommendations
    print(f"\n💡 BUSINESS RECOMMENDATIONS:")
    print("-" * 40)
    
    total_revenue = df[sales_col].sum()
    avg_sale = df[sales_col].mean()
    median_sale = df[sales_col].median()
    
    if avg_sale > median_sale * 1.5:
        print("• Focus on high-value customers - your average is much higher than median")
    
    if len(outliers) > len(df) * 0.05:
        print("• Consider separate strategies for outlier transactions")
    
    premium_sales = df[df[sales_col] > df[sales_col].quantile(0.8)][sales_col].sum()
    premium_share = premium_sales / total_revenue * 100
    
    if premium_share > 50:
        print(f"• {premium_share:.1f}% of revenue comes from top 20% of sales - protect these customers!")
    
    print(f"• Consider upselling - median customer spends ${median_sale:.2f}, but average is ${avg_sale:.2f}")

def create_detailed_reports(df):
    """Create detailed Excel reports"""

    print(f"\n📋 CREATING DETAILED REPORTS...")
    print("-" * 40)

    # Detect product columns
    product_cols = [col for col in df.columns if any(keyword in col.lower()
                    for keyword in ['product', 'item', 'category'])]

    # Pick numeric sales columns only
    numeric_sales_cols = [col for col in df.columns 
                          if any(k in col.lower() for k in ['sales', 'revenue', 'amount', 'total', 'price'])
                          and pd.api.types.is_numeric_dtype(df[col])]

    # If nothing matched, fall back to first numeric column
    if not numeric_sales_cols:
        numeric_sales_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    if not numeric_sales_cols:
        print("❌ No numeric columns found for detailed report!")
        return

    with pd.ExcelWriter('detailed_sales_report.xlsx', engine='openpyxl') as writer:
        # Raw data
        df.to_excel(writer, sheet_name='Raw_Data', index=False)

        # Summary stats
        df.describe().to_excel(writer, sheet_name='Summary_Statistics')

        # Product analysis per numeric column
        if product_cols:
            product_col = product_cols[0]
            for num_col in numeric_sales_cols:
                product_analysis = (
                    df.groupby(product_col)[num_col]
                      .agg(['count', 'sum', 'mean', 'std', 'min', 'max'])
                      .round(2)
                )
                product_analysis.to_excel(writer, sheet_name=f'{product_col}_{num_col}')

        # Segment analysis based on first numeric sales column
        sales_col = numeric_sales_cols[0]
        df['Sales_Segment'] = pd.cut(
            df[sales_col],
            bins=[0, 100, 500, 1000, 5000, float('inf')],
            labels=['Budget', 'Standard', 'Premium', 'Luxury', 'Enterprise']
        )
        segment_summary = df.groupby('Sales_Segment')[sales_col].agg(['count', 'sum', 'mean'])
        segment_summary.to_excel(writer, sheet_name='Segment_Analysis')

    print("✅ Detailed report saved as 'detailed_sales_report.xlsx'")
#!/usr/bin/env python3
"""
Sales Dataset Generator for Analytics Project
Author: Marshal v k
Date: 2024
Description: Generates realistic sales data for data analysis and visualization projects
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os
from pathlib import Path

class SalesDataGenerator:
    """
    A class to generate realistic sales data for analysis projects.
    """
    
    def __init__(self, seed=42):
        """
        Initialize the generator with configuration data.
        
        Args:
            seed (int): Random seed for reproducible results
        """
        random.seed(seed)
        np.random.seed(seed)
        
        # Product categories and subcategories
        self.categories = {
            'Electronics': ['Smartphones', 'Laptops', 'Tablets', 'Headphones', 'Cameras', 'Smart Watches', 'Gaming Consoles'],
            'Clothing': ['Shirts', 'Pants', 'Dresses', 'Shoes', 'Accessories', 'Outerwear', 'Underwear'],
            'Home & Garden': ['Furniture', 'Kitchen Appliances', 'Decor', 'Garden Tools', 'Bedding', 'Lighting', 'Storage'],
            'Sports & Outdoors': ['Fitness Equipment', 'Outdoor Gear', 'Sports Apparel', 'Team Sports', 'Water Sports', 'Cycling'],
            'Books & Media': ['Fiction Books', 'Non-Fiction', 'E-Books', 'Magazines', 'Audio Books', 'DVDs'],
            'Beauty & Personal Care': ['Skincare', 'Makeup', 'Hair Care', 'Fragrances', 'Personal Hygiene', 'Oral Care'],
            'Automotive': ['Car Parts', 'Tools', 'Accessories', 'Maintenance', 'Electronics', 'Tires'],
            'Food & Beverages': ['Snacks', 'Beverages', 'Organic Foods', 'Frozen Foods', 'Condiments', 'Health Foods']
        }
        
        # Geographic data
        self.regions = ['North America', 'South America', 'Europe', 'Asia Pacific', 'Middle East & Africa']
        self.countries = ['USA', 'Canada', 'Mexico', 'UK', 'Germany', 'France', 'Japan', 'Australia', 'Brazil', 'India', 
                         'Spain', 'Italy', 'Netherlands', 'South Korea', 'Singapore', 'UAE', 'South Africa']
        self.cities = ['New York', 'Los Angeles', 'Chicago', 'London', 'Berlin', 'Paris', 'Tokyo', 'Sydney', 
                      'Toronto', 'Mumbai', 'Madrid', 'Rome', 'Amsterdam', 'Seoul', 'Singapore', 'Dubai', 'Cape Town']
        
        # Business data
        self.customer_segments = ['Consumer', 'Corporate', 'Small Business']
        self.sales_channels = ['Online', 'Retail Store', 'Phone', 'Mail Order']
        self.shipping_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']
        
        # Pricing configuration by category (min, max prices)
        self.price_ranges = {
            'Electronics': (50, 2000),
            'Clothing': (15, 200),
            'Home & Garden': (25, 500),
            'Sports & Outdoors': (20, 300),
            'Books & Media': (5, 50),
            'Beauty & Personal Care': (10, 100),
            'Automotive': (15, 800),
            'Food & Beverages': (3, 30)
        }
        
        # Profit margins by category (base margin)
        self.profit_margins = {
            'Electronics': 0.15,
            'Clothing': 0.45,
            'Home & Garden': 0.25,
            'Sports & Outdoors': 0.30,
            'Books & Media': 0.35,
            'Beauty & Personal Care': 0.50,
            'Automotive': 0.20,
            'Food & Beverages': 0.15
        }
    
    def generate_customer_list(self, num_customers=200):
        """Generate list of customer IDs."""
        return [f"CUST-{str(i+1).zfill(4)}" for i in range(num_customers)]
    
    def generate_order_date(self, start_date='2023-01-01', end_date='2024-12-31'):
        """Generate random order date within the specified range."""
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        # Add seasonal weighting (higher sales in Nov-Dec)
        random_days = random.randint(0, (end - start).days)
        order_date = start + timedelta(days=random_days)
        
        # Boost Q4 sales probability
        if order_date.month in [11, 12]:
            if random.random() < 0.3:  # 30% chance to generate another Q4 date
                q4_start = datetime(order_date.year, 11, 1)
                q4_end = datetime(order_date.year, 12, 31)
                random_q4_days = random.randint(0, (q4_end - q4_start).days)
                order_date = q4_start + timedelta(days=random_q4_days)
        
        return order_date
    
    def generate_ship_date(self, order_date):
        """Generate ship date based on order date (1-7 days later)."""
        ship_delay = random.randint(1, 7)
        return order_date + timedelta(days=ship_delay)
    
    def generate_product_data(self):
        """Generate product category, subcategory, and name."""
        category = random.choice(list(self.categories.keys()))
        subcategory = random.choice(self.categories[category])
        product_name = f"{subcategory} Product {random.randint(1, 100)}"
        return category, subcategory, product_name
    
    def generate_pricing_data(self, category):
        """Generate realistic pricing based on category."""
        price_min, price_max = self.price_ranges[category]
        
        # Generate unit price
        unit_price = round(random.uniform(price_min, price_max), 2)
        
        # Generate quantity (electronics typically lower quantities)
        if category == 'Electronics':
            quantity = random.randint(1, 3)
        else:
            quantity = random.randint(1, 10)
        
        # Calculate sales
        sales = round(unit_price * quantity, 2)
        
        # Generate discount (30% chance of discount)
        discount = 0
        if random.random() < 0.3:
            discount = round(random.uniform(0, sales * 0.2), 2)  # Up to 20% discount
        
        # Calculate profit
        base_margin = self.profit_margins[category]
        actual_margin = base_margin * random.uniform(0.7, 1.3)  # Add variance
        profit = round((sales - discount) * actual_margin, 2)
        
        return unit_price, quantity, sales, discount, profit
    
    def generate_single_record(self, order_id, customers):
        """Generate a single sales record."""
        # Dates
        order_date = self.generate_order_date()
        ship_date = self.generate_ship_date(order_date)
        
        # Product information
        category, subcategory, product_name = self.generate_product_data()
        
        # Geographic and business data
        customer_id = random.choice(customers)
        region = random.choice(self.regions)
        country = random.choice(self.countries)
        city = random.choice(self.cities)
        segment = random.choice(self.customer_segments)
        channel = random.choice(self.sales_channels)
        shipping = random.choice(self.shipping_modes)
        
        # Pricing data
        unit_price, quantity, sales, discount, profit = self.generate_pricing_data(category)
        
        # Calculate metrics
        discount_percent = round((discount / sales) * 100, 2) if sales > 0 else 0
        profit_margin_percent = round((profit / sales) * 100, 2) if sales > 0 else 0
        
        return {
            'Order ID': f"ORD-{str(order_id).zfill(6)}",
            'Order Date': order_date.strftime('%Y-%m-%d'),
            'Ship Date': ship_date.strftime('%Y-%m-%d'),
            'Ship Mode': shipping,
            'Customer ID': customer_id,
            'Customer Segment': segment,
            'Sales Channel': channel,
            'Country': country,
            'City': city,
            'Region': region,
            'Category': category,
            'Sub-Category': subcategory,
            'Product Name': product_name,
            'Sales': sales,
            'Quantity': quantity,
            'Unit Price': unit_price,
            'Discount': discount,
            'Profit': profit,
            'Discount %': discount_percent,
            'Profit Margin %': profit_margin_percent
        }
    
    def generate_dataset(self, num_records=1000):
        """
        Generate complete sales dataset.
        
        Args:
            num_records (int): Number of records to generate
            
        Returns:
            pandas.DataFrame: Generated sales dataset
        """
        print(f"Generating sales dataset with {num_records:,} records...")
        
        customers = self.generate_customer_list()
        records = []
        
        # Generate records with progress indication
        for i in range(num_records):
            if (i + 1) % 1000 == 0 or i == num_records - 1:
                print(f"Progress: {i+1:,}/{num_records:,} records ({((i+1)/num_records)*100:.1f}%)")
            
            record = self.generate_single_record(i + 1, customers)
            records.append(record)
        
        df = pd.DataFrame(records)
        print(f"Dataset generated successfully!")
        return df
    
    def save_dataset(self, df, filename=None, file_format='csv'):
        """
        Save dataset to file.
        
        Args:
            df (pandas.DataFrame): Dataset to save
            filename (str): Custom filename (optional)
            file_format (str): File format ('csv', 'excel', 'json')
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"sales_dataset_{len(df)}_records_{timestamp}"
        
        # Create data directory if it doesn't exist
        data_dir = Path('data')
        data_dir.mkdir(exist_ok=True)
        
        if file_format.lower() == 'csv':
            filepath = data_dir / f"{filename}.csv"
            df.to_csv(filepath, index=False)
            print(f"Dataset saved as CSV: {filepath}")
            
        elif file_format.lower() == 'excel':
            filepath = data_dir / f"{filename}.xlsx"
            df.to_excel(filepath, index=False)
            print(f"Dataset saved as Excel: {filepath}")
            
        elif file_format.lower() == 'json':
            filepath = data_dir / f"{filename}.json"
            df.to_json(filepath, orient='records', indent=2)
            print(f"Dataset saved as JSON: {filepath}")
        
        return filepath
    
    def generate_summary_report(self, df):
        """Generate summary statistics for the dataset."""
        print("\n" + "="*50)
        print("SALES DATASET SUMMARY REPORT")
        print("="*50)
        
        print(f"Total Records: {len(df):,}")
        print(f"Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")
        print(f"Total Revenue: ${df['Sales'].sum():,.2f}")
        print(f"Total Profit: ${df['Profit'].sum():,.2f}")
        print(f"Average Order Value: ${df['Sales'].mean():.2f}")
        print(f"Overall Profit Margin: {(df['Profit'].sum() / df['Sales'].sum() * 100):.1f}%")
        
        print(f"\nUnique Customers: {df['Customer ID'].nunique():,}")
        print(f"Unique Products: {df['Product Name'].nunique():,}")
        print(f"Categories: {df['Category'].nunique()}")
        print(f"Regions: {df['Region'].nunique()}")
        
        print(f"\nTop 5 Categories by Revenue:")
        category_revenue = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
        for i, (category, revenue) in enumerate(category_revenue.head().items(), 1):
            print(f"{i}. {category}: ${revenue:,.2f}")
        
        print(f"\nTop 5 Regions by Revenue:")
        region_revenue = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
        for i, (region, revenue) in enumerate(region_revenue.head().items(), 1):
            print(f"{i}. {region}: ${revenue:,.2f}")
        
        print("="*50)


def main():
    """Main function to generate sales dataset."""
    print("Sales Dataset Generator for Analytics Projects")
    print("=" * 50)
    
    # Configuration
    DATASET_SIZES = {
        '1': 500,
        '2': 1000,
        '3': 2500,
        '4': 5000,
        '5': 10000
    }
    
    print("Choose dataset size:")
    for key, value in DATASET_SIZES.items():
        print(f"{key}. {value:,} records")
    
    # Get user input
    while True:
        choice = input("\nEnter your choice (1-5): ").strip()
        if choice in DATASET_SIZES:
            num_records = DATASET_SIZES[choice]
            break
        print("Invalid choice. Please enter 1-5.")
    
    # Generate dataset
    generator = SalesDataGenerator(seed=42)
    df = generator.generate_dataset(num_records)
    
    # Save dataset
    filename = f"sales_dataset_{num_records}_records"
    filepath = generator.save_dataset(df, filename, 'csv')
    
    # Generate summary report
    generator.generate_summary_report(df)
    
    # Save additional formats (optional)
    save_additional = input(f"\nSave additional formats? (json/excel/no): ").strip().lower()
    if save_additional == 'json':
        generator.save_dataset(df, filename, 'json')
    elif save_additional == 'excel':
        generator.save_dataset(df, filename, 'excel')
    
    print(f"\n✅ Dataset generation complete!")
    print(f"📁 Files saved in: ./data/")
    print(f"🔗 Ready for GitHub upload!")
    
    return df


if __name__ == "__main__":
    # Example usage for automated generation
    generator = SalesDataGenerator(seed=42)
    
    # Generate different sized datasets
    datasets = {
        'small': 1000,
        'medium': 5000,
        'large': 10000
    }
    
    # Uncomment to generate all sizes automatically
    # for size_name, num_records in datasets.items():
    #     print(f"\nGenerating {size_name} dataset...")
    #     df = generator.generate_dataset(num_records)
    #     generator.save_dataset(df, f"sales_dataset_{size_name}_{num_records}", 'csv')
    #     generator.generate_summary_report(df)
    
    # Interactive mode
    dataset = main()

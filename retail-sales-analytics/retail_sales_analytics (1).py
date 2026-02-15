import numpy as np
import pandas as pd
import warnings
import os
warnings.filterwarnings('ignore')

# Set display options for better readability
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Define output directory (current directory or specified path)
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()

print("="*80)
print("RETAIL SALES ANALYTICS - DATA ANALYSIS PROJECT")
print("="*80)


# PART 1: DATA GENERATION (Simulating Real-World Dataset)

print("\n[1] GENERATING SAMPLE DATASET...")

np.random.seed(42)

# Generate realistic retail data
n_records = 1000

data = {
    'transaction_id': [f'TXN{str(i).zfill(5)}' for i in range(1, n_records + 1)],
    'date': pd.date_range(start='2023-01-01', periods=n_records, freq='8h'),
    'customer_id': np.random.choice([f'CUST{str(i).zfill(4)}' for i in range(1, 201)], n_records),
    'product_category': np.random.choice(['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books'], n_records, p=[0.25, 0.30, 0.20, 0.15, 0.10]),
    'product_name': np.random.choice(['Product A', 'Product B', 'Product C', 'Product D', 'Product E'], n_records),
    'quantity': np.random.randint(1, 10, n_records),
    'unit_price': np.random.uniform(10, 500, n_records).round(2),
    'discount_percent': np.random.choice([0, 5, 10, 15, 20], n_records, p=[0.40, 0.25, 0.20, 0.10, 0.05]),
    'payment_method': np.random.choice(['Credit Card', 'Debit Card', 'Cash', 'Digital Wallet'], n_records, p=[0.45, 0.30, 0.15, 0.10]),
    'region': np.random.choice(['North', 'South', 'East', 'West'], n_records)
}

df = pd.DataFrame(data)

# Add some realistic missing values
missing_indices = np.random.choice(df.index, size=int(n_records * 0.02), replace=False)
df.loc[missing_indices, 'discount_percent'] = np.nan

print(f"[OK] Generated {len(df)} transaction records")
print(f"     Columns: {', '.join(df.columns)}")


# PART 2: DATA EXPLORATION

print("\n[2] DATA EXPLORATION")
print("-" * 80)

print("\nDataset Overview:")
print(df.head(10))

print("\n\nDataset Information:")
print(df.info())

print("\n\nBasic Statistics:")
print(df.describe())

print("\n\nMissing Values:")
print(df.isnull().sum())


# PART 3: DATA CLEANING & FEATURE ENGINEERING
print("\n[3] DATA CLEANING & FEATURE ENGINEERING")
print("-" * 80)

# Fill missing discount values with 0 (no discount)
df['discount_percent'].fillna(0, inplace=True)
print("[OK] Filled missing discount values with 0")

# Calculate derived columns using NumPy operations
df['subtotal'] = (df['quantity'] * df['unit_price']).round(2)
df['discount_amount'] = (df['subtotal'] * df['discount_percent'] / 100).round(2)
df['total_amount'] = (df['subtotal'] - df['discount_amount']).round(2)

# Extract time-based features
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.day_name()
df['hour'] = df['date'].dt.hour

print("[OK] Created calculated fields: subtotal, discount_amount, total_amount")
print("[OK] Extracted time-based features: year, month, day_of_week, hour")


# PART 4: SALES ANALYSIS

print("\n[4] SALES ANALYSIS")
print("-" * 80)

# Overall sales metrics
total_revenue = df['total_amount'].sum()
total_transactions = len(df)
avg_transaction_value = df['total_amount'].mean()
total_items_sold = df['quantity'].sum()

print(f"\nOverall Performance:")
print(f"  Total Revenue: ${total_revenue:,.2f}")
print(f"  Total Transactions: {total_transactions:,}")
print(f"  Average Transaction Value: ${avg_transaction_value:.2f}")
print(f"  Total Items Sold: {total_items_sold:,}")

# Sales by category
print("\n\nSales by Product Category:")
category_sales = df.groupby('product_category').agg({
    'total_amount': ['sum', 'mean', 'count'],
    'quantity': 'sum'
}).round(2)
category_sales.columns = ['Total_Revenue', 'Avg_Transaction', 'Num_Transactions', 'Items_Sold']
category_sales = category_sales.sort_values('Total_Revenue', ascending=False)
print(category_sales)

# Sales by region
print("\n\nSales by Region:")
region_sales = df.groupby('region').agg({
    'total_amount': 'sum',
    'transaction_id': 'count'
}).round(2)
region_sales.columns = ['Total_Revenue', 'Num_Transactions']
region_sales['Avg_Transaction'] = (region_sales['Total_Revenue'] / region_sales['Num_Transactions']).round(2)
region_sales = region_sales.sort_values('Total_Revenue', ascending=False)
print(region_sales)


# PART 5: TIME-BASED ANALYSIS

print("\n[5] TIME-BASED ANALYSIS")
print("-" * 80)

# Monthly sales trend
monthly_sales = df.groupby('month')['total_amount'].sum().round(2)
print("\nMonthly Sales Revenue:")
for month, revenue in monthly_sales.items():
    print(f"  Month {month}: ${revenue:,.2f}")

# Day of week analysis
print("\n\nSales by Day of Week:")
dow_sales = df.groupby('day_of_week')['total_amount'].agg(['sum', 'mean', 'count']).round(2)
dow_sales.columns = ['Total_Revenue', 'Avg_Transaction', 'Num_Transactions']
# Order by typical week order
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_sales = dow_sales.reindex([d for d in day_order if d in dow_sales.index])
print(dow_sales)

# Peak shopping hours
print("\n\nPeak Shopping Hours (Top 5):")
hour_sales = df.groupby('hour')['total_amount'].sum().sort_values(ascending=False).head(5).round(2)
for hour, revenue in hour_sales.items():
    print(f"  {hour}:00 - ${revenue:,.2f}")

# PART 6: CUSTOMER ANALYSIS

print("\n[6] CUSTOMER ANALYSIS")
print("-" * 80)

# Customer segmentation
customer_metrics = df.groupby('customer_id').agg({
    'total_amount': 'sum',
    'transaction_id': 'count',
    'quantity': 'sum'
}).round(2)
customer_metrics.columns = ['Total_Spent', 'Num_Purchases', 'Total_Items']
customer_metrics['Avg_Purchase_Value'] = (customer_metrics['Total_Spent'] / customer_metrics['Num_Purchases']).round(2)

# Top customers
print("\nTop 10 Customers by Revenue:")
top_customers = customer_metrics.sort_values('Total_Spent', ascending=False).head(10)
print(top_customers)

# Customer value distribution using NumPy percentiles
print("\n\nCustomer Value Distribution:")
percentiles = [25, 50, 75, 90, 95]
for p in percentiles:
    value = np.percentile(customer_metrics['Total_Spent'], p)
    print(f"  {p}th percentile: ${value:.2f}")


# PART 7: PAYMENT METHOD & DISCOUNT ANALYSIS

print("\n[7] PAYMENT METHOD & DISCOUNT ANALYSIS")
print("-" * 80)

# Payment method preferences
print("\nPayment Method Distribution:")
payment_analysis = df.groupby('payment_method').agg({
    'transaction_id': 'count',
    'total_amount': 'sum'
}).round(2)
payment_analysis.columns = ['Num_Transactions', 'Total_Revenue']
payment_analysis['Percentage'] = ((payment_analysis['Num_Transactions'] / len(df)) * 100).round(2)
print(payment_analysis.sort_values('Total_Revenue', ascending=False))

# Discount effectiveness
print("\n\nDiscount Analysis:")
discount_groups = df.groupby('discount_percent').agg({
    'transaction_id': 'count',
    'total_amount': 'sum',
    'quantity': 'mean'
}).round(2)
discount_groups.columns = ['Num_Transactions', 'Total_Revenue', 'Avg_Quantity']
print(discount_groups)


# PART 8: ADVANCED ANALYTICS WITH NUMPY

print("\n[8] ADVANCED ANALYTICS")
print("-" * 80)

# Correlation analysis
print("\nCorrelation Matrix (Numerical Features):")
numeric_cols = ['quantity', 'unit_price', 'discount_percent', 'total_amount']
correlation_matrix = df[numeric_cols].corr().round(3)
print(correlation_matrix)

# Revenue volatility by category (Standard Deviation)
print("\n\nRevenue Volatility by Category (Std Dev):")
volatility = df.groupby('product_category')['total_amount'].std().sort_values(ascending=False).round(2)
for category, std in volatility.items():
    print(f"  {category}: ${std:.2f}")

# Outlier detection using IQR method
Q1 = df['total_amount'].quantile(0.25)
Q3 = df['total_amount'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['total_amount'] < (Q1 - 1.5 * IQR)) | (df['total_amount'] > (Q3 + 1.5 * IQR))]
print(f"\n\nOutlier Transactions (IQR method): {len(outliers)} out of {len(df)} ({len(outliers)/len(df)*100:.2f}%)")


# PART 9: KEY INSIGHTS & RECOMMENDATIONS

print("\n[9] KEY INSIGHTS & RECOMMENDATIONS")
print("-" * 80)

# Find best performing category
best_category = category_sales.index[0]
best_category_revenue = category_sales.iloc[0]['Total_Revenue']

# Find best performing region
best_region = region_sales.index[0]

# Most popular payment method
most_popular_payment = payment_analysis.sort_values('Num_Transactions', ascending=False).index[0]

# Best day for sales
best_day = dow_sales.sort_values('Total_Revenue', ascending=False).index[0]

print("\nKey Findings:")
print(f"  1. Best Product Category: {best_category} (${best_category_revenue:,.2f} revenue)")
print(f"  2. Strongest Region: {best_region}")
print(f"  3. Most Popular Payment: {most_popular_payment}")
print(f"  4. Best Sales Day: {best_day}")
print(f"  5. Average Transaction Value: ${avg_transaction_value:.2f}")

print("\nRecommendations:")
print(f"  - Focus marketing efforts on {best_category} products")
print(f"  - Expand operations in {best_region} region")
print(f"  - Optimize {most_popular_payment} payment processing")
print(f"  - Increase promotions on {best_day}s")
print(f"  - Investigate high-value outlier transactions for upselling opportunities")


# PART 10: EXPORT RESULTS

print("\n[10] EXPORTING RESULTS")
print("-" * 80)

# Save cleaned dataset
df.to_csv(os.path.join(OUTPUT_DIR, 'sales_data_cleaned.csv'), index=False)
print("[OK] Saved cleaned dataset: sales_data_cleaned.csv")

# Save customer metrics
customer_metrics.to_csv(os.path.join(OUTPUT_DIR, 'customer_metrics.csv'))
print("[OK] Saved customer analysis: customer_metrics.csv")

# Save category summary
category_sales.to_csv(os.path.join(OUTPUT_DIR, 'category_summary.csv'))
print("[OK] Saved category summary: category_summary.csv")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nFiles generated:")
print("  1. sales_data_cleaned.csv - Complete cleaned dataset")
print("  2. customer_metrics.csv - Customer segmentation analysis")
print("  3. category_summary.csv - Product category performance")

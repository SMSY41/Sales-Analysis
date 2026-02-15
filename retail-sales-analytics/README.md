# Retail Sales Analytics - Data Analytics Portfolio Project

## 📊 Project Overview
A comprehensive data analytics project demonstrating proficiency in **NumPy** and **Pandas** through real-world retail sales analysis. This project showcases data cleaning, exploration, feature engineering, and advanced analytical techniques.

## 🎯 Project Objectives
- Perform end-to-end data analysis on retail transactions
- Extract actionable business insights from sales data
- Demonstrate advanced NumPy and Pandas capabilities
- Apply statistical methods for customer segmentation
- Generate data-driven recommendations for business growth

## 🛠️ Technologies Used
- **Python 3.x**
- **NumPy** - Numerical computing and statistical operations
- **Pandas** - Data manipulation and analysis

## 📁 Project Structure
```
retail-sales-analytics/
│
├── retail_sales_analytics.py      # Main analysis script
├── sales_data_cleaned.csv          # Cleaned dataset (1000 records)
├── customer_metrics.csv            # Customer segmentation analysis
├── category_summary.csv            # Product category performance
└── README.md                       # Project documentation
```

## 🔍 Analysis Components

### 1. Data Generation & Simulation
- Created realistic retail dataset with 1,000 transactions
- 10 features including transaction details, customer info, and sales metrics
- Simulated missing values (~2%) for realistic data cleaning scenarios

### 2. Data Exploration
- Dataset overview and structure analysis
- Statistical summaries (mean, median, std, quartiles)
- Missing value identification and assessment
- Data type validation

### 3. Data Cleaning & Feature Engineering
- Handled missing values using domain-appropriate strategies
- Created calculated fields:
  - `subtotal` = quantity × unit_price
  - `discount_amount` = subtotal × discount_percent / 100
  - `total_amount` = subtotal - discount_amount
- Extracted time-based features (year, month, day_of_week, hour)

### 4. Sales Performance Analysis
- **Overall Metrics:**
  - Total Revenue: $1.16M
  - Average Transaction Value: $1,187.70
  - Total Items Sold: 4,957
  
- **Category Analysis:** Identified top-performing product categories
- **Regional Analysis:** Compared sales performance across regions
- **Trend Analysis:** Monthly and daily sales patterns

### 5. Time-Based Analysis
- Monthly revenue trends across 11 months
- Day-of-week performance comparison
- Peak shopping hours identification
- Seasonal pattern detection

### 6. Customer Analytics
- Customer segmentation by spending behavior
- RFM-style analysis (Recency, Frequency, Monetary)
- Customer lifetime value distribution
- Top customer identification (top 10 by revenue)
- Percentile analysis (25th, 50th, 75th, 90th, 95th)

### 7. Payment & Discount Analysis
- Payment method preference distribution
- Discount effectiveness measurement
- Payment-sales correlation analysis

### 8. Advanced Analytics with NumPy
- **Correlation Analysis:** Identified relationships between numerical features
- **Volatility Measurement:** Calculated revenue standard deviation by category
- **Outlier Detection:** Applied IQR method to identify anomalous transactions
- **Statistical Computations:** Leveraged NumPy for efficient calculations

### 9. Business Insights & Recommendations
Generated actionable insights including:
- Best-performing product categories
- Strongest sales regions
- Most popular payment methods
- Optimal promotion timing
- Customer value optimization opportunities

## 📈 Key Findings

### Top Insights
1. **Best Category:** Clothing generated $353K (30% of total revenue)
2. **Strongest Region:** West region led with $302K in sales
3. **Payment Preference:** Credit Card (46% of transactions)
4. **Peak Day:** Wednesday showed highest sales performance
5. **Customer Concentration:** Top 10 customers contributed significantly to revenue

### Technical Highlights
- **Correlation:** Strong positive correlation (0.68) between unit_price and total_amount
- **Outliers:** Identified 10 high-value transactions (1% of total)
- **Customer Distribution:** 75th percentile customer spent $8,173

## 🚀 How to Run

### Prerequisites
```bash
pip install numpy pandas
```

### Execution
```bash
python retail_sales_analytics.py
```

### Output Files
The script generates three CSV files:
1. `sales_data_cleaned.csv` - Complete cleaned dataset
2. `customer_metrics.csv` - Customer-level analytics
3. `category_summary.csv` - Product category summaries

## 💡 Skills Demonstrated

### NumPy Skills
- Array operations and vectorization
- Statistical functions (mean, median, std, percentiles)
- Random data generation with seed control
- Correlation matrix computation
- Efficient numerical computations

### Pandas Skills
- DataFrame creation and manipulation
- Data cleaning and transformation
- GroupBy aggregations
- Time series feature extraction
- Multi-index operations
- Missing value handling
- CSV I/O operations
- DateTime operations

### Analytical Skills
- Exploratory Data Analysis (EDA)
- Feature engineering
- Customer segmentation
- Business metrics calculation
- Trend analysis
- Outlier detection
- Statistical inference

## 📊 Sample Visualizations (Conceptual)

While this project focuses on data analysis, the outputs are structured for easy visualization:
- Time series: Monthly sales trends
- Bar charts: Category and region performance
- Distributions: Customer value percentiles
- Correlation heatmap: Feature relationships

## 🎓 Learning Outcomes

This project demonstrates:
1. **Data Wrangling:** Cleaning and preparing real-world messy data
2. **Feature Engineering:** Creating meaningful derived features
3. **Aggregation Mastery:** Complex GroupBy operations with multiple aggregations
4. **Statistical Analysis:** Applying statistical methods for insights
5. **Business Acumen:** Translating data into actionable recommendations
6. **Code Quality:** Clean, documented, and reproducible analysis

## 🔮 Future Enhancements

Potential extensions to this project:
- Add data visualization using Matplotlib/Seaborn
- Implement predictive models (sales forecasting)
- Customer churn prediction analysis
- Market basket analysis
- A/B testing framework
- Real-time dashboard integration

## 👤 Author
Data Analytics Portfolio Project

## 📄 License
This project is open source and available for educational purposes.

---

**Note:** This project uses simulated data for demonstration purposes. The analysis techniques and code structure are applicable to real-world datasets.

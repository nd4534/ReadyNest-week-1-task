import pandas as pd

# 1. Load the dataset (Use relative paths so it runs on any machine)
df = pd.read_csv(r'dataset\Global_Superstore2.csv', encoding='latin1')

# 2. Drop Postal Code (Since you've decided to exclude it)
if 'Postal Code' in df.columns:
    df.drop(columns=['Postal Code'], inplace=True)

# 3. Handle any other missing values
# Check for nulls in critical columns (like Product Name or Category) and handle them
df.dropna(subset=['Product Name', 'Category'], inplace=True)

# 4. Standardize Data Types
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Convert numeric columns to appropriate floats/ints
numeric_cols = ['Sales', 'Quantity', 'Discount', 'Profit', 'Shipping Cost']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 5. Export cleaned dataset
df.to_csv(r'outputs\cleaned_dataset.csv', index=False)

# ==========================================
# 5. GENERATE STATISTICAL OUTPUTS
# ==========================================

# Calculate descriptive stats for numeric columns
numeric_cols = ['Sales', 'Quantity', 'Discount', 'Profit', 'Shipping Cost']
stats = df[numeric_cols].describe()

# Save the statistics CSV
stats.to_csv(r'outputs\descriptive_statistics.csv')

# Create a clean text summary file
with open(r'outputs\statistical_summary.txt', 'w', encoding='utf-8') as f:
    f.write("==================================================\n")
    f.write("      GLOBAL SUPERSTORE DATASET SUMMARY\n")
    f.write("==================================================\n")
    f.write(f"Total Transactions Processed: {len(df)}\n")
    f.write(f"Date Range Analyzed: {df['Order Date'].min().strftime('%Y-%m-%d')} to {df['Order Date'].max().strftime('%Y-%m-%d')}\n\n")
    f.write("Key Financial Performance Metrics:\n")
    f.write(f"  - Total Sales: ${df['Sales'].sum():,.2f}\n")
    f.write(f"  - Total Profit: ${df['Profit'].sum():,.2f}\n")
    f.write(f"  - Overall Profit Margin: {(df['Profit'].sum() / df['Sales'].sum()) * 100:.2f}%\n")

# Plain text print statements to prevent terminal encoding crashes
print("SUCCESS: Data cleaning complete.")
print("SUCCESS: Descriptive statistics and text summary generated.")

# ==========================================
# 6. GENERATE DATA VISUALIZATIONS (Matplotlib Only)
# ==========================================
import matplotlib.pyplot as plt

# --- Chart 1: Univariate Analysis (Distribution of Profit) ---
plt.figure(figsize=(10, 5))
plt.hist(df['Profit'].dropna(), bins=100, color='teal', edgecolor='black', alpha=0.7)
plt.title('Distribution of Transaction Profit')
plt.xlabel('Profit ($)')
plt.ylabel('Count of Orders')
plt.xlim(-1000, 2000) 
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(r'outputs\charts\profit_distribution.png', dpi=300)
plt.close()

# --- Chart 2: Bivariate Analysis (Sales & Profit Trends Over Time) ---
df['YearMonth'] = df['Order Date'].dt.to_period('M')
monthly_trend = df.groupby('YearMonth')[['Sales', 'Profit']].sum().reset_index()
monthly_trend['YearMonth'] = monthly_trend['YearMonth'].dt.to_timestamp()

plt.figure(figsize=(12, 6))
plt.plot(monthly_trend['YearMonth'], monthly_trend['Sales'], label='Total Sales', color='blue', linewidth=2)
plt.plot(monthly_trend['YearMonth'], monthly_trend['Profit'], label='Total Profit', color='orange', linewidth=2)
plt.title('Monthly Sales and Profit Trends')
plt.xlabel('Order Date')
plt.ylabel('Amount ($)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r'outputs\charts\sales_profit_trend.png', dpi=300)
plt.close()

# --- Chart 3: Bivariate Analysis (Sales vs. Profit Scatter Plot) ---
plt.figure(figsize=(10, 6))
plt.scatter(df['Sales'], df['Profit'], alpha=0.5, color='purple', edgecolor='none', s=20)
plt.title('Bivariate Analysis: Sales vs. Profit')
plt.xlabel('Sales ($)')
plt.ylabel('Profit ($)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r'outputs\charts\sales_vs_profit_scatter.png', dpi=300)
plt.close()

print("SUCCESS: All 3 professional charts saved cleanly inside outputs/charts/")

# ==========================================
# 7. GENERATE AUTOMATED INSIGHTS REPORT
# ==========================================

# 1. Find the biggest profit item and biggest loss item
max_profit_row = df[df['Profit'] == df['Profit'].max()].iloc[0]
min_profit_row = df[df['Profit'] == df['Profit'].min()].iloc[0]

# 2. Find the top performing category by total profit
category_perf = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
top_category = category_perf.index[0]
top_category_profit = category_perf.values[0]

# 3. Calculate the impact of high discounts (orders with discount > 20%)
high_discount_df = df[df['Discount'] > 0.2]
avg_profit_high_disc = high_discount_df['Profit'].mean()

# 4. Write the insights directly to insights.txt
with open(r'outputs\insights.txt', 'w', encoding='utf-8') as f:
    f.write("==================================================\n")
    f.write("       GLOBAL SUPERSTORE - BUSINESS INSIGHTS\n")
    f.write("==================================================\n\n")
    
    f.write("1. CATEGORY PERFORMANCE TOP DRIVER:\n")
    f.write(f"   The '{top_category}' category is the primary engine of profitability,\n")
    f.write(f"   generating a total net profit of ${top_category_profit:,.2f}.\n\n")
    
    f.write("2. PROMOTIONAL DISCOUNT RISK PROFILE:\n")
    f.write(f"   Transactions with promotional discounts exceeding 20% are highly inefficient.\n")
    f.write(f"   The average profit for these high-discount orders is ${avg_profit_high_disc:,.2f},\n")
    f.write("   indicating that aggressive discounting heavily erodes our margins.\n\n")
    
    f.write("3. ANOMALY ANALYSIS - MAXIMUM SINGLE LOSS:\n")
    f.write(f"   Our deepest single-order loss occurred on the product:\n")
    f.write(f"   '{min_profit_row['Product Name']}'\n")
    f.write(f"   resulting in a net loss of ${min_profit_row['Profit']:,.2f} in {min_profit_row['City']}, {min_profit_row['Country']}.\n")
    f.write(f"   This was heavily driven by a {min_profit_row['Discount']*100}% discount.\n\n")
    
    f.write("4. ANOMALY ANALYSIS - MAXIMUM SINGLE WIN:\n")
    f.write(f"   Our most profitable single transaction yielded ${max_profit_row['Profit']:,.2f}\n")
    f.write(f"   selling '{max_profit_row['Product Name']}' in {max_profit_row['City']}, {max_profit_row['Country']}.\n")

print("SUCCESS: Business insights file generated cleanly inside outputs/insights.txt")
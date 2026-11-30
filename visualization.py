
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("superstore.csv", sep=";")

# Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Handle missing values
df['Product Base Margin'] = df['Product Base Margin'].fillna(
    df['Product Base Margin'].median()
)

# Convert date columns into datetime format
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Display cleaned dataset information
print("\nCleaned Dataset:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

print("\nData cleaning completed successfully!")

# Visualization 1: Sales by Product Category

category_sales = df.groupby('Product Category')['Sales'].sum()

plt.figure(figsize=(9, 5))
category_sales.plot(kind='bar', color='skyblue')

plt.title('Total Sales by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig('sales_by_category.png')
plt.show()


# Visualization 2: Profit by Product Category

category_profit = df.groupby('Product Category')['Profit'].sum()

plt.figure(figsize=(9, 5))
category_profit.plot(kind='bar', color='lightgreen')

plt.title('Total Profit by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Profit')
plt.xticks(rotation=0)
plt.axhline(y=0, color='black', linewidth=0.8)
plt.tight_layout()

plt.savefig('profit_by_category.png')
plt.show()

# Visualization 3: Sales by Region

region_sales = df.groupby('Region')['Sales'].sum()

plt.figure(figsize=(9, 5))
region_sales.plot(kind='pie', autopct='%1.1f%%', startangle=90)

plt.title('Sales Distribution by Region')
plt.ylabel('')
plt.tight_layout()

plt.savefig('sales_by_region.png')
plt.show()

# Visualization 4: Monthly Sales Trend

df['Month'] = df['Order Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o', color='purple')

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig('monthly_sales_trend.png')
plt.show()

# Visualization 5: Sales vs Profit

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x='Sales',
    y='Profit',
    hue='Product Category',
    alpha=0.6
)

plt.title('Relationship Between Sales and Profit')
plt.xlabel('Sales')
plt.ylabel('Profit')
plt.tight_layout()

plt.savefig('sales_vs_profit.png')
plt.show()



# KEY BUSINESS INSIGHTS

print("\n========== BUSINESS INSIGHTS ==========")

print("\n1. Sales by Category:")
print(category_sales.sort_values(ascending=False))

print("\n2. Profit by Category:")
print(category_profit.sort_values(ascending=False))

print("\n3. Sales by Region:")
print(region_sales.sort_values(ascending=False))

print("\n4. Highest Monthly Sales:")
print(monthly_sales.idxmax(), monthly_sales.max())

print("\n5. Lowest Monthly Sales:")
print(monthly_sales.idxmin(), monthly_sales.min())

print("\n=======================================")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "../Dataset/Sample - Superstore.csv",
    encoding="latin1"
)

print("Dataset Loaded Successfully")
print(df.head())


print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

total_sales = df['Sales'].sum()

print("\nTotal Sales:")
print(round(total_sales, 2))

sales_by_region = df.groupby('Region')['Sales'].sum()

print("\nSales by Region:")
print(sales_by_region)

top_products = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products:")
print(top_products)





# Sales by Region Chart

sales_by_region.plot(kind='bar')

plt.title('Sales by Region')
plt.xlabel('Region')
plt.ylabel('Sales')

plt.tight_layout()

plt.show()





#top 10 products bar

top_products.plot(kind='bar')

plt.title('Top 10 Products by Sales')
plt.xlabel('Product')
plt.ylabel('Sales')

plt.tight_layout()

plt.savefig('charts/top_products.png')

plt.show()






#category by sales graph

category_sales = df.groupby('Category')['Sales'].sum()

print("\nCategory-wise Sales:")
print(category_sales)

category_sales.plot(kind='bar')

plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales')

plt.tight_layout()

plt.savefig('charts/category_sales.png')

plt.show()
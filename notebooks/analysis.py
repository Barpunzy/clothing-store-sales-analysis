import pandas as pd
import matplotlib.pyplot as plt
print("Welcome to clothing store sales analysis!!")
store_name = "Fashion Hub"

print("Store Name: ",store_name)

data = pd.read_csv("data/sales.csv")
print(data)

print(data.head())
print(data.tail())
print(data.info())
print("Data Size: ",data.shape)

#statistical summary
print(data.describe())

#Columns
print(data.columns)

#datatypes
print(data.dtypes)

#unique products
print(data['Product'].unique())
print(data['Product'].nunique())

#count sales by category
print(data['Category'].value_counts())


#Business Questions
print("\n\n------------CLOTHING STORE REPORT--------------\n")
print("Total transaction: ",len(data))
print("Number of products: ",data['Product'].nunique())
print("Most Expensive item: ",data['Price'].max())
print("Cheapest Item: ",data['Price'].min())
print("Average Product price: ",data['Price'].mean())
print("Total quantity sold: ",data['Quantity'].sum())


#avg quantity per transaction
print("Average quantity per transaction: ",data['Quantity'].mean())

print("Total transaction for each product: ",)
print("Highest quantity in a transaction: ",data['Quantity'].max())


#---------------------DATA CLEANING---------------------#
messy = pd.read_csv("data/messy_sales.csv")
print(messy)

#identifying missing values
print(messy.isnull())
print(messy.isnull().sum())

#handling missing values
messy['Quantity'] = messy['Quantity'].fillna(messy['Quantity'].median())
messy['Price'] = messy['Price'].fillna(messy['Price'].median())
print(messy)

#checking for duplicates
print(messy.duplicated())
print(messy.duplicated().sum())

messy = messy.drop_duplicates()

print(messy['Order_ID'].duplicated().sum())

print(messy[messy['Price']<0])

messy = messy[messy['Price']>0]
print(messy)
messy.to_csv('data/cleaned_sales.csv',index='False')


data = pd.read_csv("data/cleaned_sales.csv")
print(data.head())

data['Revenue']=data['Price']*data['Quantity']
print(data)

total_revenue = data['Revenue'].sum()
print("Total Revenue: ",total_revenue)

product_revenue = data.groupby('Product')['Revenue'].sum()
print(product_revenue)

best_product = product_revenue.idxmax()
print(best_product)
print("Best perfcorming product: ",best_product)

#Analysing revenue by category
category_revenue= data.groupby('Category')['Revenue'].sum()
print(category_revenue)
best_category = category_revenue.idxmax()
print(best_category)

#total quantity sold
total_quantity = data['Quantity'].sum()
print("Total Quantity sold: ",total_quantity)

#Average Order Value(AOV)
aov = data['Revenue'].mean()
print("Aov: ",aov)


#-------------- Clothing store report--------------#
print('\n-------------- Clothing store report--------------')
print('Total Revenue: Rs.',data['Revenue'].sum())
print("Total items sold: Rs.",data['Quantity'].sum())
print('Total transaction: ',len(data))
print('Best Product: ',product_revenue.idxmax())
print('Best Category: ',category_revenue.idxmax())
print('Average Order Value: ',aov)

print(category_revenue)


#------------BAR CHART-------------#
# plt.bar(category_revenue.index,category_revenue.values)
# plt.title("Category Sales Report")
# plt.xlabel('Category')
# plt.ylabel("Revenue (in Rs.)")
#plt.show()

#-----------PIE CHART--------------#
# plt.pie(category_revenue.values,
#         labels=category_revenue.index,
#         autopct='%1.1f%%')
# plt.title("Revenue Distribution by Category")
#plt.show()


#------------LINE CHART------------#
daily_revenue = data.groupby('Date')['Revenue'].sum()
print(daily_revenue)
plt.plot(daily_revenue.index,daily_revenue.values,marker='o')
plt.title("Daily Revenue Trend")
plt.xlabel('Date')
plt.ylabel("Revenue (in Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('data/daily_revenue.png')
plt.show()


#Calculate key business metrics
total_revenue = data['Revenue'].sum()
total_quantity=data['Quantity'].sum()
total_orders = len(data)

average_order_revenue = total_revenue/total_orders
product_revenue = data.groupby('Product')['Revenue'].sum()
category_revenue = data.groupby('Category')['Revenue'].sum()

print('\n-----------Clothing Store Sales Report--------------')
print('Total Transaction: ',total_orders)
print('Total Quantity: ',total_quantity)
print("Total Revenue: ",total_revenue)
print("Average Revenue per transaction: ",average_order_revenue)

print("Revenue by product:\n",product_revenue)
print('Revenue by category:\n',category_revenue)

print("Top Product: ",product_revenue.idxmax())
print("Top Category: ",category_revenue.idxmax())
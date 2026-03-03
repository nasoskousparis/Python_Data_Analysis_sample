import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel("C:/Users/kosti/OneDrive - Αριστοτέλειο Πανεπιστήμιο Θεσσαλονίκης/Attachments/τρεχον_εξαμηνο/finance_liquor_sales.xlsx")
data=data.dropna()
data=data.drop_duplicates()
data['city']=data['city'].str.upper()
data['county']=data['county'].str.upper()
data['category_name']=data['category_name'].str.upper()
data['vendor_name']=data['vendor_name'].str.upper()

data['date']=pd.to_datetime(data["date"],format='%d/%m/%Y')


###Διάκριση του είδους με τις περισσότερες πωλήσεις σε κάθε ταχυδρομικό κώδικα.


most_popular_item=data.groupby(['zip_code','item_number'])['bottles_sold'].sum().reset_index()

most_popular_item=most_popular_item.sort_values(by='bottles_sold',ascending=False)

print("The 5 most popular items per town (zip code) are:\n")
print(most_popular_item.head(5),"\n")

###Υπολογισμός του ποσοστού πωλήσεων για κάθε κατάστημα (σε δολάρια).

sales_per=(data.groupby('store_name')['sale_dollars'].sum()/data['sale_dollars'].sum())*100

print('Sales Percentage Share by Store is:\n')
print(sales_per,'\n')


###γραφικη διεπαφη

#bottles sold - zip code


plt.figure(figsize=(10,6))
plt.barh( most_popular_item['zip_code'].head(10).astype(str),most_popular_item['bottles_sold'].head(10),color='red')
plt.title('Bottles Per Area Sold')
plt.ylabel("Zipcode")
plt.xlabel("Bottles Sold")
plt.gca().invert_yaxis()
plt.show()

plt.scatter(most_popular_item['zip_code'].head(10).astype(str),most_popular_item['bottles_sold'].head(10), color='green')
plt.title('Bottles Per Area Sold')
plt.xlabel("Zipcode")
plt.ylabel("Bottles Sold")
plt.show()

#sales by store - sales%

top_10 = sales_per.sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
top_15 = sales_per.head(15)
plt.barh(top_10.index, top_10.values, color='blue')

plt.title('Sales Percentage by Store (Top 10)')
plt.xlabel("% Sales")
plt.ylabel("Store Name")
plt.gca().invert_yaxis()
plt.show()




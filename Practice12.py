import pandas as pd
inventory_df = pd.DataFrame({
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'HDMI Cable'],
    'Price': [1200, 25, 75, 300, 15],
    'Stock': [15, 120, 0, 8, 45],
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Accessories']
}, index=['P101', 'P102', 'P103', 'P104', 'P105'])
print(inventory_df)
# print(inventory_df)
# print("\nP-1")
# products=inventory_df.Product
# print(products)
# print("\nP-2")
# keyboards=inventory_df.iloc[2,1]
# print(keyboards)
# print("\nP-3")
# product1=inventory_df.loc['P102',['Product','Stock']]
# print(product1)
# product2=inventory_df.loc['P104',['Product','Stock']]
# print(product2)
# print("\nP-4")
# out_of_stock=inventory_df.loc[inventory_df.Stock==0]
# print(out_of_stock)
print("\nP-5")
premium_accessories= inventory_df.loc[(inventory_df.Category=='Accessories') & (inventory_df.Price>20)]
print(premium_accessories)
print("\nP-6")

import pandas as pd
review=pd.read_csv("E:/Learning Pandas/orders.csv")
# print("\n******** Read CSV *********")
# print(review)
# print("\n******** Overview the CSV File *********")
# print(review.head())
#
# print("\n******** Select the column *********")
# select_column=review.Country
# print(select_column)
# rev=review['Country']
# print(rev)
# print("\n********** Index based Selection   ***********")
# print("\n******** Select the column with specific value *********")
# select_column=review.Country[0]
# print(select_column)
# other_select_column=review['Country'][0]
# print(other_select_column)
# print("\n******** Single Row Selection *********")
# print(review.iloc[0])     ######  Column name with Select row
# print(review.iloc[3])
# print(review.iloc[39])
# print("\n******** Single Column Selection *********")
# print(review.iloc[:, 0])    ####### Index value with selected column
# print(review.iloc[:, 3])
# print("\n**********     Range of Row Selection    ***********")
# print(review.iloc[0:3,0])  ######   Specific column and range of row
# print(review.iloc[0:3,8])
# print("\n******** Pass a list of Position *********")
# print(review.iloc[[0,3,39],8])  ###### some specific row and select column
# print("\n******** Negative Indexing *********")
# print(review.iloc[-15:])

# print("\n******** Label Based Selection *********")
# print("\n********   Specific Cell by Name   ******")
# print(review.loc[0,'Country'])
# print(review.loc[39,'Country'])
# print("\n********   Select Multiple Columns *********")
# print(review.loc[:,['OrderID','CustomerName','Country','Category']])    ####### Some specific column and all row

# print("\n********   Slicing with loc   ******")
# print(review.loc[0:10])
'''Loc works for name or level,if it works like iloc,it can be hard code,
example: Index number:A,B,C,D,U,I,O .Index number A-D needs to print it follows
the iloc it prints A,B,C to solve this problem I need to take A-U.But somehow I
do not know the what will be my next index.TO solve this problem loc exclude and
do not remove the last index'''
# print(review.iloc[0:10])
# #####   iloc works for indexing, and it follows the python core concept

# print("\n******** Manipulating the Index *********")
# print(review.set_index("Country"))  ## index name changing.If you want to set an index as another column.that column will be set as index and previous index column will be right move.
# print("\n*******    Create Boolean Mask     ********")
# print(review.Country=='USA')
# print("\n*******    Filter Row by Condition     ********")
# print(review.loc[review.Country=='USA'])
# print("\n*******    Logical And(&)   ********")
# print(review.loc[(review.Country=='USA') & (review.Shipped=='Yes')])
# print("\n*******    Logical Or(|)   ********")
# print(review.loc[(review.Country=='USA') | (review.Shipped=='No')])
# print("\n******    isin Filter  ******")
# print(review.loc[review.Country.isin(['USA','Italy'])])     ## No need to write multiple equal
# print("\n*******    Find Missing Values(isnull) *******")
# print(review.loc[review.Price.isnull()])
# print("\n*******    Find the without Missing Values(notnull) *******")
# print(review.loc[review.Price.notnull()])
print("\n******     ADD New Columns *******")
review['critic'] = 'everyone'
review.to_csv('orders.csv') ####    Save my csv file
print(review)
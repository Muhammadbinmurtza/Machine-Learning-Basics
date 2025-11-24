# encoding categorical values
# 1- label encoding
# 2- one hot encoding


# label encoding converts categorical values into numerical values
# one hot encoding creates a new column for each category and assigns a binary value (0 or 1) to indicate the presence of that category
# one hot encoding is useful when the categorical variable is nominal (no order) while label encoding is useful for ordinal variables (with order)

#LABEL ENCODING

from sklearn.preprocessing import LabelEncoder, OneHotEncoder
import pandas as pd

df = pd.read_csv('sample_data.csv')

df_label = df.copy()
le = LabelEncoder()
df_label['encoded_gender'] = le.fit_transform(df_label['gender'])
df_label['passed_encoded'] = le.fit_transform(df_label['passed'])
# print("Label Encoded DataFrame:\n")
# print(df_label[['name','gender','encoded_gender','passed','passed_encoded']])

df_encoded = pd.get_dummies(df_label, columns=['city'])
print("\nOne Hot Encoded DataFrame: (city) \n")
print(df_encoded)
df_encoded['is_Lahore'] = df_encoded['city_Lahore'].astype(int)
df_encoded['is_Karachi'] = df_encoded['city_Karachi'].astype(int)  
df_encoded['is_Islamabad'] = df_encoded['city_Islamabad'].astype(int)
print("\nWith Binary Columns:\n")   
print(df_encoded)

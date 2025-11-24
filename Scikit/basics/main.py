import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie','David', 'Eva'],
    'Age': [25, None, 35, 40, None],
    'Salary': [70000, 80000, 90000, 100000, 110000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

print(df.isnull().sum())

# df_drop = df.dropna(axis=0)
# print(df_drop)

# df['Age'].fillna(df['Age'].mean(), inplace=True)
# print(df)

print(df.isnull().mean()* 100)
import pandas as pd
from sklearn.model_selection  import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler

df = pd.read_csv('working_hours_salary.csv')
df = df[['working_hours','salary']]

standard_scaler = StandardScaler()
standard_scaled = standard_scaler.fit_transform(df)
print("Standard Scaler Output:")
print(pd.DataFrame(standard_scaled, columns=['working_hours','salary']))

minmax_scaler = MinMaxScaler()
minmax_scaled = minmax_scaler.fit_transform(df)
print("MinMax Scaler Output:")  
print(pd.DataFrame(minmax_scaled, columns=['working_hours','salary']))


x = df[['working_hours']]
y = df[['salary']]
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
print("X_train:\n", x_train)
print("X_test:\n", x_test)
print("Y_train:\n", y_train)
print("Y_test:\n", y_test)
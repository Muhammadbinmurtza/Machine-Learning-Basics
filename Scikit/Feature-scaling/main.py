"""# Feature scaling 
# 1- standard scaler
# 2 
"""
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.model_selection import train_test_split
import pandas as pd

# scaler = StandardScaler()
# X_scaled = scaler.fit_transform()

# scaler = MinMaxScaler()
# X_scaled = scaler.fit_transform()

data = {
    'StudyHours': [1, 2, 3, 4, 5, ],
    'Scores': [40,50, 60, 70, 80]
}
df = pd.DataFrame(data)

Standard_scaler = StandardScaler()
Standard_scaled = Standard_scaler.fit_transform(df)

print("standard scaler output")
print(pd.DataFrame(Standard_scaled, columns=['StudyHours', 'Scores']))


MinMax_scaler = MinMaxScaler()
MinMax_scaled = MinMax_scaler.fit_transform(df)
print("MinMax scaler output")
print(pd.DataFrame(MinMax_scaled, columns=['StudyHours', 'Scores']))


x = df[['StudyHours']]
y = df[['Scores']] 

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=42)

print("X_train:\n", x_train)

print("X_test:\n", x_test) 
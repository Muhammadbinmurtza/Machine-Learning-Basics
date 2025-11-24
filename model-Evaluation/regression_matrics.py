from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

"""
MAE, MSE, RMSE regression metrics

MAE: Mean Absolute Error
1- Take the mistake difference
2- remove the minus sign or absolute value
3- sum all the mistake values
4- divide by the number of students


MSE: Mean Squared Error
1- Make the mistakes big by multiplying them by themselves or take square
2- sum all the squared mistake values
3- divide by the number of students

RMSE: Root Mean Squared Error
1- taking thesquare root of MSE value

"""

real_scores = [90,80,70,60,100]
predicted_scores = [80,85,75,70,95]

mae = mean_absolute_error(real_scores, predicted_scores)

mse = mean_squared_error(real_scores, predicted_scores)

rmse = np.sqrt(mse)

print("Mean Absolute Error (MAE):", mae)  # used when we want to know average error
print("Mean Squared Error (MSE):", mse) # used when we want to penalize larger errors
print("Root Mean Squared Error (RMSE):", rmse) # used when we want to penalize larger errors but in the same unit as the target variable
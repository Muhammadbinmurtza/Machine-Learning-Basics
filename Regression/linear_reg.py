"""
linear regression
1- finds a pattern in old data
2- straight line 
3- predicts number by using the straight line relationship between the input you provide and the output from the older data
4- y = m*x + b
"""

from sklearn.linear_model import LinearRegression
"""
Syntax:

model = LinearRegression()  # create a linear regression model instance
model.fit(x,y)
model.predict([[value]])  # predict the output for a given input value
[[value ]]  === 2D list 
putt input in 2D list format
we train model on 2D array so while predicting also we have to provide input in 2D array format

experience:
1- it's not about the line , its about the story
2- 5 rows use to start
3- accuracy is not always the goal
"""

x = [[1], [2], [3], [4], [5]]  # input data (2D list)
y = [40,50,65,75,90]

model = LinearRegression()

model.fit(x,y)

hours = float(input("how much hours have you studied: "))

predicted_marks = model.predict([[hours]])
print(f"based on your hours {hours} you may score around {predicted_marks}")
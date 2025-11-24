"""
Is Fever > 100
    yes > cough
        yes > flu
        No > maybe
    No - No flu
"""

from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()

x = [
    [7,2], # Apple
    [8,3], # Apple
    [9,8], # Orange
    [10,9] # Orange
]

y = [0,0,1,1]

model.fit(x,y)

size = float(input("Enter the fruit size in cm : "))
shade = float(input("Enter the shade of fruit (1-10)"))

result = model.predict([[size,shade]])[0]
if(shade<11 and shade>0):
    if result == 0:
        print("The fruit maybe is Apple")
    else:
        print("the fruit maybe is Orange")

else:
    print("Wrong shade input")
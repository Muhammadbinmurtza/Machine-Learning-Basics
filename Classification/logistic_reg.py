from sklearn.linear_model import LogisticRegression

x = [[1],[2],[3],[4],[5]]

y =[0,0,1,1,1]

model = LogisticRegression()

model.fit(x,y)

hours = float(input("enter the hours you studied:"))

result = model.predict([[hours]])[0]

if result == 1:
    print(f"based on {hours}, you are likely to pass")
else:
    print(f"Based on {hours} you are likely to fail")
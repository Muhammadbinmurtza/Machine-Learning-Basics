from sklearn.metrics import confusion_matrix


"""
4 points machine guessed &  actual result

TP
    pass & pass
TN
    fail & fail
FP
    pass & fail
FN
    fail & pass
"""

y_true = [1,0,1,1,0,1,0,0,1,0]
y_pred = [1,0,1,0,0,1,1,0,1,0]

cm = confusion_matrix(y_true,y_pred)
print("Confusion Matrix:\n", cm)
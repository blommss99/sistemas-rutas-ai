from sklearn.tree import DecisionTreeClassifier

X = [[0, 0], [1, 1]]
y = [0, 1]

modelo = DecisionTreeClassifier()
modelo.fit(X, y)

print(modelo.predict([[2, 2]]))


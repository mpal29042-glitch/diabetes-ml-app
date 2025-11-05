import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

# kaggle dataset path (Pima Indians Diabetes)
df = pd.read_csv("diabetes.csv")   # yahi file hum abhi download karenge

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

print("accuracy:", model.score(X_test, y_test))

pickle.dump(model, open("model.pkl","wb"))
print("accuracy:", model.score(X_test, y_test))

pickle.dump(model, open("model.pkl", "wb"))

print("model training done ✅")

import pandas as pd
data=pd.read_csv("DATA/housing.csv" , sep=r"\s+" , header=None)

import pickle

from sklearn.model_selection import train_test_split


print("shape:", data.shape)
print("\ncoloumns")
print(data.columns)

print("\nFirst 5 rows:")
print(data.head())

print("\nInformation:")
print(data.info())

print("\nstatistical summary:")
print(data.describe())

print("\nMissing values:")
print(data.isnull().sum())

print("\nduplicate rows:")
print(data.duplicated().sum())

data.columns =[ "CRIM", "ZN", "INDUS", "CHAS", "NOX", "RM", "AGE","DIS", "RAD","TAX", "PTRATIO", "B", "LSTAT","MEDV"]
print(data.head())

x=data.drop("MEDV", axis=1)
y=data["MEDV"]

print("features:")
print(x.head())

print("\ntarget:")
print(y.head())

x_train, x_test, y_train , y_test = train_test_split(x, y, test_size=0.2, random_state=42)
print("training features:",x_train.shape )
print("testing features:",x_test.shape)
print("training target:", y_train.shape)
print("testing target:", y_test.shape)

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(x_train,y_train)

with open("house_model.pkl", "wb") as file: pickle.dump(model, file)
print("Model saved successfully!")

predictions = model.predict(x_test)
print(predictions[:5])
print(y_test[:5])

from sklearn.metrics import mean_absolute_error
mae= mean_absolute_error(y_test , predictions)
print("Mean absolute error:", mae)

from sklearn.metrics import r2_score
r2=r2_score(y_test , predictions) 
print("R² Score:" , r2)

predictions = model.predict(x_test)
new_house=[[0.1,18.0,2.31,0,0.538,6.575,65.2,4.09,1,296,15.3,396.90,4.98]]
predicted_prices=model.predict(new_house)
print("Predicted House Price:", predicted_prices[0])


# House Price Prediction System

## Description

This project predicts house prices using Machine Learning.

A Linear Regression model is trained using housing data containing 13 features. The trained model is then saved and used to predict the price of a new house based on user-provided details.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Pickle

## Project Structure

- `DATA/housing.csv` – Housing dataset used for training.
- `SRC/load_data.py` – Loads and prepares the data, trains and evaluates the model, and saves the trained model.
- `SRC/predict_house.py` – Loads the saved model and predicts the price of a new house.
- `house_model.pkl` – Saved trained machine learning model.
- `requirements.txt` – Required Python libraries.

## Machine Learning Model

The project uses Linear Regression.

The dataset is divided into:

- 80% training data
- 20% testing data

The model is evaluated using:

- Mean Absolute Error (MAE)
- R² Score

## Input Features

The model uses 13 features to predict the house price:

1. Crime rate
2. Residential land zoning
3. Non-retail business area
4. Charles River proximity
5. Nitric oxide concentration
6. Average number of rooms
7. Age of houses
8. Distance to employment centres
9. Highway accessibility
10. Property tax rate
11. Pupil-teacher ratio
12. Black population index
13. Lower-status population percentage

## How to Run

First install the required libraries:

`pip install -r requirements.txt`

Then run `load_data.py` to train the model and create the saved model file.

After that, run `predict_house.py` and enter the requested house details.

The program will display the predicted house price.
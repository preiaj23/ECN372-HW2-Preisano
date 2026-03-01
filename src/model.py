import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def load_data():
    train_data = pd.read_csv("data/raw/train.csv")
    test_data = pd.read_csv("data/raw/test.csv")
    return train_data, test_data

def preprocess_data(train_data, test_data):
    # Strip whitespace from all column names
    train_data.columns = train_data.columns.astype(str).str.strip()
    test_data.columns = test_data.columns.astype(str).str.strip()

    # Target
    y_train = train_data["shares"]
    y_test = test_data["shares"]

    # Features: explicitly drop url if it exists, then keep only numeric columns
    X_train = train_data.drop(columns=["shares"], errors="ignore")
    X_test = test_data.drop(columns=["shares"], errors="ignore")

    X_train = X_train.drop(columns=["url"], errors="ignore").select_dtypes(include=["number"])
    X_test = X_test.drop(columns=["url"], errors="ignore").select_dtypes(include=["number"])

    return X_train, y_train, X_test, y_test

def train_model(X_train, y_train):
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    return mse

def main():
    train_data, test_data = load_data()
    X_train, y_train, X_test, y_test = preprocess_data(train_data, test_data)
    model = train_model(X_train, y_train)
    mse = evaluate_model(model, X_test, y_test)
    print(f"MSE: {mse}")

if __name__ == "__main__":
    main()
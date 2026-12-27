
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# 1. Load the sales dataset
df = pd.read_csv("sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

# 2. Calculate total revenue for each month
monthly_sales = (
    df.groupby("Date")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Date")
)

# 3. Create a numerical month column
monthly_sales["Month_Number"] = np.arange(len(monthly_sales))

X = monthly_sales[["Month_Number"]]
y = monthly_sales["Revenue"]

# 4. Divide data into training and testing sets
# First 18 months: training
# Last 6 months: testing

X_train = X.iloc[:18]
X_test = X.iloc[18:]

y_train = y.iloc[:18]
y_test = y.iloc[18:]

# 5. Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predict revenue for the test period
test_predictions = model.predict(X_test)

# 7. Evaluate model performance
mae = mean_absolute_error(y_test, test_predictions)

# Baseline: use previous month's actual revenue
baseline_predictions = monthly_sales["Revenue"].iloc[17:23].values

baseline_mae = mean_absolute_error(
    y_test,
    baseline_predictions
)

print("MODEL EVALUATION")
print("----------------")
print("Linear Regression MAE:", round(mae, 2))
print("Baseline MAE:", round(baseline_mae, 2))

if mae < baseline_mae:
    print("Linear Regression performs better than the baseline.")
else:
    print("The baseline performs better than Linear Regression.")

# 8. Train the model on all available historical data
model.fit(X, y)

# 9. Predict revenue for the next 3 months
future_months = np.arange(len(monthly_sales), len(monthly_sales) + 3)

future_predictions = model.predict(
    pd.DataFrame({"Month_Number": future_months})
)

# 10. Create future dates
future_dates = pd.date_range(
    start=monthly_sales["Date"].max() + pd.DateOffset(months=1),
    periods=3,
    freq="MS"
)

# 11. Store forecast results
forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted_Revenue": future_predictions.round(2)
})

print("\nNEXT 3 MONTHS REVENUE FORECAST")
print("-----------------------------")
print(forecast_df)

# 12. Save forecast to CSV
forecast_df.to_csv("sales_forecast.csv", index=False)

print("\nForecast saved successfully!")

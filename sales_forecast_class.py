import pandas as pd
import json
from sales_utils import validate_sales, sales_lambda

class SalesForecast:
    def __init__(self, product):
        self.product = product
        self.sales_data = pd.DataFrame()
        self.predicted_sales = {}

    def load_sales_data(self):
        data = pd.read_csv("sales_history.csv")
        self.sales_data = data[data["Product"] == self.product]

    @validate_sales
    def trend_forecast(self):
        last_month_sales = self.sales_data["Sales"].iloc[-1]
        self.predicted_sales["Next_Month_Prediction"] = sales_lambda(last_month_sales)

    @validate_sales
    def seasonal_analysis(self):
        seasonal_avg = self.sales_data.groupby("Season")["Sales"].mean()
        self.predicted_sales["Seasonal_Average"] = seasonal_avg.to_dict()

        avg_sales = self.sales_data["Sales"].mean()
        peak_months = [
            month for month, sale in zip(
                self.sales_data["Month"], self.sales_data["Sales"]
            ) if sale > avg_sales
        ]
        self.predicted_sales["Peak_Months"] = peak_months

    def save_predictions(self):
        with open("sales_forecast.json", "w") as file:
            json.dump(self.predicted_sales, file, indent=4)

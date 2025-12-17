import matplotlib.pyplot as plt
from sales_forecast_class import SalesForecast

def main():
    forecast = SalesForecast("Laptop")
    forecast.load_sales_data()
    forecast.trend_forecast()
    forecast.seasonal_analysis()
    forecast.save_predictions()

    months = forecast.sales_data["Month"]
    sales = forecast.sales_data["Sales"]

    plt.plot(months, sales)
    plt.title("Sales Trend Forecast")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    print("Sales Forecast Completed Successfully")

if __name__ == "__main__":
    main()

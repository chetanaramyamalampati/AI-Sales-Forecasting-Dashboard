def generate_sales_insights(history_df, forecast_df) -> str:
    latest_sales = history_df["sales"].iloc[-1]
    avg_forecast = forecast_df["forecast"].mean()
    direction = "increase" if avg_forecast > latest_sales else "decrease"

    return (
        f"The forecast suggests a potential {direction} compared with the latest sales value. "
        f"Latest sales: {latest_sales}. Average forecast: {avg_forecast:.2f}. "
        "Review seasonality, promotions, inventory, and external factors before making business decisions."
    )

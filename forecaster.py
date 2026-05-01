import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def create_forecast(df: pd.DataFrame, days: int = 30) -> pd.DataFrame:
    data = df.copy().sort_values("date")
    data["day_index"] = np.arange(len(data))

    X = data[["day_index"]]
    y = data["sales"]

    model = LinearRegression()
    model.fit(X, y)

    future_index = np.arange(len(data), len(data) + days)
    future_dates = pd.date_range(data["date"].max() + pd.Timedelta(days=1), periods=days)

    forecast = model.predict(future_index.reshape(-1, 1))

    return pd.DataFrame({
        "date": future_dates,
        "forecast": forecast.round(2)
    })

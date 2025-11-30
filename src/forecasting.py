import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def prepare_monthly_series(df):
    ts = df.copy()
    ts["Order Date"] = pd.to_datetime(ts["Order Date"])
    monthly = ts.resample("M", on="Order Date").agg({"Sales":"sum", "Profit":"sum"})
    return monthly

def fit_arima(series, order=(1,1,1), periods=6):
    model = ARIMA(series, order=order)
    fitted = model.fit()
    forecast = fitted.forecast(steps=periods)
    return fitted, forecast

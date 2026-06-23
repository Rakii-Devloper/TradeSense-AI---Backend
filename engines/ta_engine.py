import pandas as pd
import pandas_ta_classic as ta

def compute_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_index()
    df["ema20"] = ta.ema(df["Close"], length=20)
    df["ema50"] = ta.ema(df["Close"], length=50)
    df["ema200"] = ta.ema(df["Close"], length=200)
    df["rsi"] = ta.rsi(df["Close"], length=14)
    df["atr"] = ta.atr(df["High"], df["Low"], df["Close"], length=14)
    return df

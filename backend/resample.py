import sqlite3
import pandas as pd

DB_PATH = "data/ticks.db"


def load_ticks(symbol: str, minutes: int = 10) -> pd.DataFrame:
    """
    Load last N minutes of tick data for a symbol from SQLite
    """
    query = f"""
        SELECT timestamp, price, size
        FROM ticks
        WHERE symbol = '{symbol}'
        ORDER BY timestamp ASC
    """

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql(query, conn)
    conn.close()

    if df.empty:
        return df

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"], format="mixed")

    df.set_index("timestamp", inplace=True)

    return df


def resample_ticks(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    """
    Resample tick data to given timeframe
    timeframe: '1S', '1T', '5T'
    """
    if df.empty:
        return df

    ohlc = df["price"].resample(timeframe).ohlc()
    mean_price = df["price"].resample(timeframe).mean()
    volume = df["size"].resample(timeframe).sum()

    result = ohlc.copy()
    result["mean_price"] = mean_price
    result["volume"] = volume

    result.dropna(inplace=True)

    return result


def get_resampled_data(symbol: str, timeframe: str) -> pd.DataFrame:
    """
    Public function used by frontend / analytics
    """
    df_ticks = load_ticks(symbol)
    return resample_ticks(df_ticks, timeframe)

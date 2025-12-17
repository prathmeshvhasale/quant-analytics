from datetime import datetime


def check_zscore_alert(
    zscore_series,
    threshold: float = 2.0
):
    """
    Check if the latest z-score crosses the threshold
    Returns alert dict or None
    """

    if zscore_series is None or zscore_series.empty:
        return None

    latest_time = zscore_series.index[-1]
    latest_z = zscore_series.iloc[-1]

    if abs(latest_z) >= threshold:
        alert = {
            "timestamp": latest_time,
            "zscore": float(latest_z),
            "threshold": threshold,
            "message": f"Z-score alert triggered: {latest_z:.2f}"
        }

        # Backend log
        print(
            f"[ALERT] {datetime.utcnow().isoformat()} | "
            f"Z={latest_z:.2f} | threshold={threshold}"
        )

        return alert

    return None

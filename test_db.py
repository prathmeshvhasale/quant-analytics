from backend.storage import fetch_last_minutes

rows = fetch_last_minutes("BTCUSDT", 1)
print("Rows fetched:", len(rows))

if rows:
    print(rows[:5])

import asyncio
import json
import threading
import websockets
from datetime import datetime

# Shared queue to pass data to storage / analytics
tick_queue = []


def normalize_tick(message: dict) -> dict:
    """
    Normalize Binance trade message to required format
    """
    return {
        "timestamp": datetime.utcfromtimestamp(message["T"] / 1000).isoformat(),
        "symbol": message["s"],
        "price": float(message["p"]),
        "size": float(message["q"]),
    }


async def binance_ws_listener(symbol: str):
    """
    Async WebSocket listener for a single symbol
    """
    url = f"wss://fstream.binance.com/ws/{symbol.lower()}@trade"

    while True:
        try:
            async with websockets.connect(url) as ws:
                print(f"[WS CONNECTED] {symbol}")

                async for msg in ws:
                    data = json.loads(msg)

                    if data.get("e") == "trade":
                        tick = normalize_tick(data)
                        tick_queue.append(tick)

        except Exception as e:
            print(f"[WS ERROR] {symbol}: {e}")
            await asyncio.sleep(2)  # reconnect delay


async def start_ws(symbols: list):
    """
    Start WebSocket listeners for all symbols
    """
    tasks = [binance_ws_listener(sym) for sym in symbols]
    await asyncio.gather(*tasks)


def start_ws_background(symbols: list):
    """
    Start WebSocket listeners in background thread
    """

    def runner():
        asyncio.run(start_ws(symbols))

    thread = threading.Thread(target=runner, daemon=True)
    thread.start()

    print("[WS] Background WebSocket thread started")

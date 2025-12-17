import time
from backend.websocket import start_ws_background, tick_queue
from backend.storage import init_db, insert_tick

init_db()
start_ws_background(["btcusdt", "ethusdt"])

while True:
    if tick_queue:
        tick = tick_queue.pop(0)
        insert_tick(tick)
    time.sleep(0.01)

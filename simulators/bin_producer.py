import time, json, random
from datetime import datetime

bins = [
    {"bin_id": "B1", "lat": 13.05, "lon": 80.25, "fill": 20},
    {"bin_id": "B2", "lat": 13.07, "lon": 80.27, "fill": 35},
]

print("🟢 Bin Simulator Running (Realistic Fill)...")

while True:
    for b in bins:

        # Fill slowly (realistic)
        surge = random.randint(1, 8)
        b["fill"] += surge

        # Reset after overflow (simulate truck pickup)
        if b["fill"] > 100:
            print(f"✅ Truck collected {b['bin_id']} → Resetting fill")
            b["fill"] = random.randint(15, 30)

        event = {
            "bin_id": b["bin_id"],
            "lat": b["lat"],
            "lon": b["lon"],
            "fill_level": b["fill"],
            "timestamp": datetime.utcnow().isoformat()
        }

        with open("data/bins/live.jsonl", "a") as f:
            f.write(json.dumps(event) + "\n")

        print("BIN EVENT:", event)

    time.sleep(3)
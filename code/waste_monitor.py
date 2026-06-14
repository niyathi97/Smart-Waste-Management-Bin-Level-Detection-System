import random
import time
import pandas as pd
from datetime import datetime
import os

# Bin height in cm
BIN_HEIGHT = 30

# CSV file path
file_path = "../data/bin_logs.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(file_path):
    df = pd.DataFrame(columns=[
        "Timestamp",
        "Distance_cm",
        "Fill_Percentage",
        "Bin_Status",
        "Alert"
    ])
    df.to_csv(file_path, index=False)

while True:

    # Simulate ultrasonic sensor reading
    distance = random.randint(2, 30)

    # Calculate fill percentage
    fill = ((BIN_HEIGHT - distance) / BIN_HEIGHT) * 100
    fill = round(fill, 1)

    # Determine bin status
    if fill < 30:
        status = "Empty 🟢"
        alert = "No Alert"
    elif fill < 80:
        status = "Half Full 🟡"
        alert = "Monitor"
    else:
        status = "Full 🔴"
        alert = "Collect Waste"

    # Display output
    print("\n===== Smart Waste Monitoring System =====")
    print(f"Distance        : {distance} cm")
    print(f"Fill Percentage : {fill} %")
    print(f"Bin Status      : {status}")
    print(f"Alert           : {alert}")

    # Save to CSV
    data = {
        "Timestamp": datetime.now(),
        "Distance_cm": distance,
        "Fill_Percentage": fill,
        "Bin_Status": status,
        "Alert": alert
    }

    pd.DataFrame([data]).to_csv(
        file_path,
        mode="a",
        header=False,
        index=False
    )

    time.sleep(5)
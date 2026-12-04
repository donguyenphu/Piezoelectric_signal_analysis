import serial
import csv
from datetime import datetime

PORT = "COM8"
BAUD_RATE = 115200
OUTPUT_FILE = "sensor_data_practice.csv"

with serial.Serial(PORT, BAUD_RATE, timeout = 1) as ser:
    import time
    time.sleep(2)

    print(f"Recording data to {OUTPUT_FILE}")
    print("Press Ctrl+C to stop.")

    try:
        with open(
            OUTPUT_FILE, "w", newline = "", encoding = "utf-8"
        ) as file:
            writer = csv.writer(file)

            while True:
                line = ser.readline().decode(
                    "utf-8", errors = "replace"
                ).strip()

                if not line:
                    continue

                row = next(csv.reader([line]))
                writer.writerow(row)

                # save immediately
                file.flush()

                print(line)

    except KeyboardInterrupt:
        print("\nRecording Stopped")

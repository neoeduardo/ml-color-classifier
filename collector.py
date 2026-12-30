import csv
import os
import time
import serial

PORT = "COM5"
FILE = "colors.csv"
READINGS = 5


def measure(arduino):
    arduino.reset_input_buffer()
    arduino.write(b"m")
    parts = arduino.readline().decode(errors="ignore").strip().split(",")
    return parts if len(parts) == 3 else None


with serial.Serial(PORT, 9600, timeout=3) as arduino:
    time.sleep(2)
    is_new = not os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["r", "g", "b", "color"])

        while True:
            color = input("\nColor name - or empty to quit): ").strip().lower()
            if not color:
                break
            input("Place the sample and press Enter...")

            for _ in range(READINGS):
                values = measure(arduino)
                if values:
                    writer.writerow(values + [color])
                    print(values)
                else:
                    print("Read failed. Check the port and the Arduino sketch.")
            f.flush()
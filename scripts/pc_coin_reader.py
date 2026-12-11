import serial

PORT = "COM3"  # Update to your ESP32's COM port (e.g., "COM4" or "/dev/ttyUSB0")
BAUD = 115200

with serial.Serial(PORT, BAUD, timeout=1) as ser:
    print(f"Listening on {PORT} at {BAUD} baud...")
    while True:
        line = ser.readline().decode("utf-8", errors="ignore").strip()
        if line.startswith("COIN:"):
            value = int(line.split(":", 1)[1])
            print(f"Received coin value: ₱{value}")
        elif line:
            print(f"ESP32: {line}")
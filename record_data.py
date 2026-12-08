import serial
import csv
import time
import serial.tools.list_ports

# 1. Print available ports so we can find the right one!
ports = serial.tools.list_ports.comports()
print("Available COM ports:")
for port, desc, hwid in sorted(ports):
    print(f"{port}: {desc} [{hwid}]")

# IMPORTANT: Change this to the correct port from the list above
SERIAL_PORT = 'COM9' 
BAUD_RATE = 115200
FILENAME = 'raw_data.csv'

print(f"\nAttempting to connect to {SERIAL_PORT}...")

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
    time.sleep(2) # Wait for connection
    print("Recording... Press Ctrl+C in the terminal to stop.")
    
    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Timestamp', 'X', 'Y', 'Z'])
        
        while True:
            line = ser.readline().decode('utf-8').strip()
            if line:
                data = line.split(',')
                if len(data) == 4:
                    writer.writerow(data)
                    print(f"Saved: {data}") # Print to screen so you know it's working!

except KeyboardInterrupt:
    print(f"\nDone! Data saved to {FILENAME}")
except Exception as e:
    print(f"\nERROR: Could not connect. Reason: {e}")
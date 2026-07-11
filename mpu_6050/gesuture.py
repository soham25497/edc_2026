import serial
import time
import csv

# --- CONFIGURATION ---
COM_PORT = 'COM5'  # Update to your specific port (e.g., 'COM3' on Windows)
BAUD_RATE = 115200
#FILE_NAME = 'circle_gestures.csv'
#FILE_NAME = 'idle.csv'
FILE_NAME = 'random.csv'

# Define headers matching the MPU-6500 output order
# Typically: AccelX, AccelY, AccelZ, GyroX, GyroY, GyroZ
HEADERS = ['timestamp', 'accel_x', 'accel_y', 'accel_z', 'gyro_x', 'gyro_y', 'gyro_z']
# ---------------------

try:
    ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
    print(f"Connected to {COM_PORT}.")
    print("Recording data... Press Ctrl+C to stop and save.")
    
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        
        # Write the header row first so your dataset is labeled
        writer.writerow(HEADERS)
        
        # Flush initial junk serial data that might accumulate during boot-up
        ser.reset_input_buffer()
        
        while True:
            if ser.in_waiting > 0:
                # Read the line from serial, decode it, and strip whitespace
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                
                # Skip truly empty lines
                if not line:
                    continue
                
                # Split the comma-separated string into a list
                data = line.split(',')
                
                # Append a high-resolution timestamp
                current_time = time.time()
                data.insert(0, current_time)
                
                # Write to the CSV file
                writer.writerow(data)
                
                # CRUCIAL: Print to console so you can see exactly what's arriving!
                print(f"Received raw line: {line} -> Split data: {data}")

except KeyboardInterrupt:
    print(f"\nRecording stopped. Data saved to {FILE_NAME}")
    if 'ser' in locals() and ser.is_open:
        ser.close()
except Exception as e:
    print(f"Error: {e}")
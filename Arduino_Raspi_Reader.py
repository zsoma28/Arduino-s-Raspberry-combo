import serial
import time

ser = serial.Serial('/dev/ttyACM0', 9600)  # Cseréld ki a portot, ha más (pl. />

while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8').rstrip()
        print(line)  # Kiírja: "Homerseklet: 25.00 Paratartalom: 50.00"
    time.sleep(1)

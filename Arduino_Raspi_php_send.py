import requests
import serial
import time

apikey = "123456789"

# Adatok kuldese a sajat php api-ra
def send_data_to_api(temperature, humidity):
    url = f'http://192.168.0.181/sensor/insert_data_apikey.php?api_key={apikey}&temperature={temperature}&humidity={humidity}'
    print(f"Kuldesi URL: {url}")
    try:
        response = requests.get(url)
        print(f"Valasz kod: {response.status_code}")
        print(f"Valasz szoveg: {response.text}")
        
        if response.status_code == 200:
            print(f"Sikeres adatkuuldes: Homerseklet={temperature}, Paratartalom={humidity}")
        else:
            print(f"Sikertelen adatkuuldes: {response.status_code}")
    except Exception as e:
        print(f"Hiba a kuldes soran: {e}")

ser = serial.Serial('/dev/ttyACM0', 9600)  # Cseréld ki a portot, ha más (pl. /dev/ttyUSB0)

# Vegtelen ciklus 10 masodperces idokozonken
while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8').rstrip()
        print(line)  # Kiírja: "Homerseklet: 25.00 Paratartalom: 50.00"
        
        try:
            # Parse the line: assuming format "Homerseklet: XX.XX Paratartalom: XX.XX"
            parts = line.split()
            if len(parts) == 4 and parts[0] == "Homerseklet:" and parts[2] == "Paratartalom:":
                temperature = round(float(parts[1]), 2)
                humidity = round(float(parts[3]), 2)
                print(f"{temperature:05.2f}*C {humidity:05.2f}%")
                
                # Adatok kuldese
                send_data_to_api(temperature, humidity)
            else:
                print("Ervenytelen formatumu adat")
        except ValueError:
            print("Ervenytelen adat ertekesites")
    else:
        print("Nincs uj adat a soros porton")
    
    # 10 masodperces varakozas
    time.sleep(10)

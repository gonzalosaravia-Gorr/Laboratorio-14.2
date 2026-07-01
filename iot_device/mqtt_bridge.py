import os
import time

API_URL = os.environ.get("API_URL")

print("MQTT Bridge iniciado")
print("API_URL =", API_URL)

while True:
    time.sleep(10)

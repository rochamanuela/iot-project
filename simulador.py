import requests
import random
import time

WRITE_API = "6VU4XGG9HVQB11SY"  # coloque sua write key
CANAL = "3156940"

URL = "https://api.thingspeak.com/update"

def gerar_valor(base, ruido, prob_pico, pico_min, pico_max):
    v = base + random.uniform(-ruido, ruido)
    if random.random() < prob_pico:
        v = random.uniform(pico_min, pico_max)
    return round(v, 2)

while True:
    poluentes = gerar_valor(30, 5, 0.1, 70, 100)
    ruido = gerar_valor(40, 8, 0.1, 80, 100)

    params = {
        "api_key": WRITE_API,
        "field1": poluentes,
        "field2": ruido
    }

    r = requests.post(URL, params=params)
    print("Enviado:", poluentes, ruido, "| Status:", r.status_code)

    time.sleep(15)  # a cada 15s

import json
import time
import random
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect('localhost', 1883)

def fake_temperature():
    return {
        "sensor_id": "sensor_01",
        "tipo": "temperatura",
        "localizacao": "bloco_a",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "valor": round(random.uniform(20.0, 35.0), 2),
        "unidade": "celsius"
    }

def fake_people():
    return {
        "sensor_id": "sensor_02",
        "tipo": "pessoas",
        "localizacao": "entrada_principal",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "valor": random.randint(0, 50),
        "unidade": "contagem"
    }

while True:
    client.publish('mackenzie/higienopolis/bloco_a/temperatura/sensor_01',
                   json.dumps(fake_temperature()))
    
    client.publish('mackenzie/higienopolis/entrada/pessoas/sensor_02',
                   json.dumps(fake_people()))
    
    print("Dados publicados.")
    time.sleep(5)
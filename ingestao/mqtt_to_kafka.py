import json
from datetime import datetime, timezone
import paho.mqtt.client as mqtt
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='localhost:9093',
    api_version=(3, 5, 0),
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

TOPICO_KAFKA = {
    'temperatura': 'livinglab.meteorologico.temperatura',
    'umidade':     'livinglab.meteorologico.umidade',
    'pessoas':     'livinglab.movimento.pessoas',
}

def on_message(client, userdata, message):
    payload = json.loads(message.payload.decode('utf-8'))
    tipo = payload.get('tipo')
    topico = TOPICO_KAFKA.get(tipo, 'livinglab.geral')
    
    payload.setdefault('timestamp', datetime.now(timezone.utc).isoformat())
    
    producer.send(topico, value=payload)
    print(f"[{topico}] Mensagem enviada: {payload}")

client = mqtt.Client()
client.on_message = on_message
client.connect('localhost', 1883)
client.subscribe('mackenzie/#')
client.loop_forever()
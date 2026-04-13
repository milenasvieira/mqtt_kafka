import json
from datetime import datetime, timezone
from kafka import KafkaConsumer
from pymongo import MongoClient

mongo_client = MongoClient(
    'mongodb://admin:admin123@localhost:27017/'
)
db = mongo_client['livinglab']

consumer = KafkaConsumer(
    'livinglab.meteorologico.temperatura',
    'livinglab.meteorologico.umidade',
    'livinglab.movimento.pessoas',
    bootstrap_servers='localhost:9093',
    api_version=(3, 5, 0),
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    group_id='livinglab-consumer-group',
    auto_offset_reset='earliest'
)

TOPIC_TO_COLLECTION = {
    'livinglab.meteorologico.temperatura': 'meteorologico',
    'livinglab.meteorologico.umidade':     'meteorologico',
    'livinglab.movimento.pessoas':         'movimento',
}

def validar(payload):
    campos_obrigatorios = ['sensor_id', 'tipo', 'valor', 'timestamp']
    return all(campo in payload for campo in campos_obrigatorios)

def enriquecer(payload):
    payload['data_ingestao'] = datetime.now(timezone.utc).isoformat()
    payload['campus'] = 'higienopolis'
    return payload

print("Consumer iniciado, aguardando mensagens...")

for message in consumer:
    payload = message.value
    topico = message.topic

    if not validar(payload):
        print(f"Payload inválido ignorado: {payload}")
        continue

    payload = enriquecer(payload)
    colecao = TOPIC_TO_COLLECTION.get(topico, 'geral')
    db[colecao].insert_one(payload)

    print(f"[{colecao}] Documento inserido: {payload}")
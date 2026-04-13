from fastapi import FastAPI, Query, HTTPException
from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
import json

app = FastAPI(
    title="Living Lab API",
    description="API para consulta de dados dos sensores do Campus Higienópolis - UPM",
    version="1.0.0"
)

mongo_client = MongoClient('mongodb://admin:admin123@localhost:27017/')
db = mongo_client['livinglab']

def serialize(doc):
    doc['_id'] = str(doc['_id'])
    return doc

@app.get("/")
def root():
    return {
        "projeto": "Living Lab - Campus Higienópolis UPM",
        "versao": "1.0.0",
        "endpoints": [
            "/sensores/meteorologico",
            "/sensores/movimento",
            "/sensores/meteorologico/{sensor_id}",
            "/sensores/movimento/{sensor_id}",
            "/sensores/meteorologico/tipo/{tipo}",
        ]
    }

@app.get("/sensores/meteorologico")
def get_meteorologico(limit: int = Query(50, ge=1, le=500)):
    docs = db['meteorologico']\
        .find()\
        .sort('timestamp', -1)\
        .limit(limit)
    return [serialize(doc) for doc in docs]

@app.get("/sensores/movimento")
def get_movimento(limit: int = Query(50, ge=1, le=500)):
    docs = db['movimento']\
        .find()\
        .sort('timestamp', -1)\
        .limit(limit)
    return [serialize(doc) for doc in docs]

@app.get("/sensores/meteorologico/{sensor_id}")
def get_meteorologico_by_sensor(sensor_id: str, limit: int = Query(50, ge=1, le=500)):
    docs = db['meteorologico']\
        .find({'sensor_id': sensor_id})\
        .sort('timestamp', -1)\
        .limit(limit)
    results = [serialize(doc) for doc in docs]
    if not results:
        raise HTTPException(status_code=404, detail=f"Sensor {sensor_id} não encontrado")
    return results

@app.get("/sensores/movimento/{sensor_id}")
def get_movimento_by_sensor(sensor_id: str, limit: int = Query(50, ge=1, le=500)):
    docs = db['movimento']\
        .find({'sensor_id': sensor_id})\
        .sort('timestamp', -1)\
        .limit(limit)
    results = [serialize(doc) for doc in docs]
    if not results:
        raise HTTPException(status_code=404, detail=f"Sensor {sensor_id} não encontrado")
    return results

@app.get("/sensores/meteorologico/tipo/{tipo}")
def get_meteorologico_by_tipo(tipo: str, limit: int = Query(50, ge=1, le=500)):
    docs = db['meteorologico']\
        .find({'tipo': tipo})\
        .sort('timestamp', -1)\
        .limit(limit)
    results = [serialize(doc) for doc in docs]
    if not results:
        raise HTTPException(status_code=404, detail=f"Tipo {tipo} não encontrado")
    return results
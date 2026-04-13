# Proposta de arquitetura para ingestão e armazenamento de dados open-source para uma plataforma Campus Living Labs

Plataforma de ingestão, processamento e armazenamento de dados IoT para o Living Lab da Universidade Presbiteriana Mackenzie, desenvolvida como parte do projeto de Iniciação Científica (PIBIC).

---

## Visão Geral

Este projeto implementa uma arquitetura de cinco camadas para gerenciar o fluxo de dados coletados pelos dispositivos operantes no campus Higienópolis da UPM, utilizando exclusivamente ferramentas open source.

```
Camada de Sensoriamento   →   simulador.py (MQTT)
         │
Camada de Ingestão        →   Mosquitto + Apache Kafka
         │
Camada de Processamento   →   consumer.py (validação + enriquecimento)
         │
Camada de Armazenamento   →   MongoDB
         │
Camada de Aplicação       →   FastAPI + Grafana
```

---

## Tecnologias Utilizadas

| Ferramenta | Versão | Função |
|---|---|---|
| Apache Kafka | 7.5.0 | Streaming e ingestão de dados |
| Mosquitto | 2 | Broker MQTT |
| MongoDB | 7 | Armazenamento NoSQL |
| FastAPI | 0.110.0 | API REST |
| Grafana | latest | Dashboard de visualização |
| Python | 3.12 | Scripts de ingestão e processamento |
| Docker Compose | - | Orquestração local dos serviços |

---

## Estrutura do Projeto

```
├── docker-compose.yml              # Orquestração de todos os serviços
├── requirements.txt                # Dependências Python
├── mosquitto/
│   └── config/
│       └── mosquitto.conf          # Configuração do broker MQTT
├── sensores/
│   └── simulator.py                # Simulador de dados de sensores
├── ingestao/
│   └── mqtt_to_kafka.py            # Ponte MQTT → Kafka
├── processamento/
│   └── consumer.py                 # Consumer Kafka → MongoDB
│   └── consumer_influx.py          # Consumer Kafka → InfluxDB (aguardando acesso)
└── aplicacao/
    └── api/
        └── main.py                 # API REST com FastAPI
```

---

## Pré-requisitos

- Python 3.12+
- Docker Desktop instalado e em execução
- Git

---

## Instalação

**1. Clone o repositório**

```bash
git clone git@github.com:milenasvieira/mqtt_kafka.git
cd projeto_kafka
```

**2. Instale as dependências Python**

```bash
pip install -r requirements.txt
```

**3. Suba os containers Docker**

```bash
docker compose up -d
```

---

## Como Executar

Abra quatro terminais separados e execute cada comando em um:

**Terminal 1 — Ponte MQTT → Kafka**
```bash
python ingestao/mqtt_to_kafka.py
```

**Terminal 2 — Simulador de sensores**
```bash
python sensores/simulador.py
```

**Terminal 3 — Consumer Kafka → MongoDB**
```bash
python processamento/consumer.py
```

**Terminal 4 — API REST**
```bash
uvicorn aplicacao.api.main:app --reload --port 8000 --host 0.0.0.0
```

---

## Interfaces de Monitoramento

| Interface | URL | Descrição |
|---|---|---|
| Kafka UI | http://localhost:8080 | Monitoramento de tópicos Kafka |
| Mongo Express | http://localhost:8081 | Visualização do banco de dados |
| API Docs (Swagger) | http://localhost:8000/docs | Documentação interativa da API |
| Grafana | http://localhost:3000 | Dashboard de visualização |

**Credenciais padrão:**
- MongoDB: `admin` / `admin123`
- Grafana: `admin` / `admin123`

---

## Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Informações da API |
| GET | `/sensores/meteorologico` | Todos os dados meteorológicos |
| GET | `/sensores/movimento` | Todos os dados de movimento |
| GET | `/sensores/meteorologico/{sensor_id}` | Dados de um sensor meteorológico específico |
| GET | `/sensores/movimento/{sensor_id}` | Dados de um sensor de movimento específico |
| GET | `/sensores/meteorologico/tipo/{tipo}` | Dados filtrados por tipo (ex: temperatura) |

Todos os endpoints aceitam o parâmetro `?limit=N` (padrão: 50, máximo: 500).

---

## Formato dos Dados

Cada documento armazenado no MongoDB segue o seguinte esquema:

```json
{
  "_id": "ObjectId",
  "sensor_id": "sensor_01",
  "tipo": "temperatura",
  "localizacao": "bloco_a",
  "timestamp": "2026-01-01T00:00:00+00:00",
  "data_ingestao": "2026-01-01T00:00:05+00:00",
  "campus": "higienopolis",
  "valor": 23.5,
  "unidade": "celsius"
}
```

---

## Tópicos Kafka

| Tópico | Descrição |
|---|---|
| `livinglab.meteorologico.temperatura` | Leituras de temperatura |
| `livinglab.meteorologico.umidade` | Leituras de umidade |
| `livinglab.movimento.pessoas` | Contagem de pessoas |

---

## Configuração do Grafana

1. Acesse http://localhost:3000 e faça login
2. Vá em **Connections → Data Sources → Add new data source**
3. Selecione o plugin **Infinity**
4. Configure a URL: `http://<seu-ip-local>:8000`
5. Clique em **Save & Test**
6. Crie painéis usando os endpoints da API como fonte de dados

---

## Próximos Passos

- [ ] Conexão com sensores físicos do campus
- [ ] Deploy na infraestrutura MackCloud
- [ ] Integração com InfluxDB para séries temporais
- [ ] Integração com PostGIS para dados espaciais
- [ ] Testes de carga e avaliação de desempenho
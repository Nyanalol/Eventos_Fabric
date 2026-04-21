# Eventos_Fabric

Envío de eventos JSON sintéticos a **Microsoft Fabric** vía **Eventstream**
(usando el protocolo de Azure Event Hubs como _custom endpoint_).

Los eventos simulan lecturas de sensores de plantas solares fotovoltaicas
: cada controlador (inversor/planta) genera un mensaje con
las lecturas de sus sensores (potencia AC/DC, irradiancia, temperaturas, etc.).

## Estructura del proyecto

```
Eventos_Fabric/
├── eventos_fabric/
│   ├── __init__.py
│   ├── config.py        # Configuración cargada desde variables de entorno
│   ├── generator.py     # Generación de eventos sintéticos
│   └── sender.py        # Lógica de envío al Eventstream
├── send_events.py       # Punto de entrada CLI
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.10+
- Dependencias en `requirements.txt`

```bash
pip install -r requirements.txt
```

## Configuración

Crea un archivo `.env` en la raíz del proyecto con los datos de tu Eventstream
de Fabric (_Custom endpoint_):

```env
EVENTHUB_CONNECTION_STR=Endpoint=sb://<namespace>.servicebus.windows.net/;...;EntityPath=<entity>
EVENTHUB_NAME=<entity_name>

# Opcionales
DELAY_SECONDS=0.1
DEMO_CONTROLLERS=1981000001,1981000002,1981000003
```

> **Importante:** `.env` no debe subirse al repositorio: contiene credenciales.

## Uso

### Modo demo (envío puntual)

Envía un número fijo de iteraciones y termina:

```bash
python send_events.py --demo
python send_events.py --demo --count 20
```

### Modo continuo

Envía eventos de forma periódica durante un tiempo determinado:

```bash
python send_events.py --continuous
python send_events.py --continuous --duration 60 --interval 120 --events 10
```

Parámetros:

| Parámetro     | Descripción                                   | Default |
|---------------|-----------------------------------------------|---------|
| `--duration`  | Duración total en minutos                     | 60      |
| `--interval`  | Segundos entre cada envío                     | 120     |
| `--events`    | Eventos por envío (repartidos entre plantas)  | 10      |

## Formato del evento

Cada mensaje se envía como un array JSON de un único elemento con la siguiente
estructura:

```json
[
  {
    "ControllerID": 1981000001,
    "sControllerID": "1981000001",
    "Quality": 0,
    "TimeStamp": "2026-04-21T10:15:30Z",
    "Tags": [
      { "NodeID": 1800, "sNodeID": "1800", "value": 3421.55, "Datatype": 8 },
      { "NodeID": 1801, "sNodeID": "1801", "value": 3580.10, "Datatype": 8 }
    ]
  }
]
```

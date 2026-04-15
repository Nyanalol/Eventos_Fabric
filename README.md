# Eventos_Fabric

Envío de eventos JSON a Microsoft Fabric vía Eventstream (protocolo Azure Event Hubs) desde archivos Excel.

## Estructura del proyecto

```
Eventos_Fabric/
├── eventos_fabric/
│   ├── __init__.py
│   ├── config.py        # Configuración cargada desde variables de entorno
│   ├── serializer.py    # Conversión de tipos Excel → JSON
│   └── sender.py        # Lógica de envío al Eventstream
├── send_events.py        # Punto de entrada CLI
├── .env.example          # Plantilla de variables de entorno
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

Copia `.env.example` a `.env` y rellena los valores con los datos de tu Eventstream de Fabric (Custom endpoint):

```env
EVENTHUB_CONNECTION_STR=Endpoint=sb://<namespace>.servicebus.windows.net/;...;EntityPath=<entity>
EVENTHUB_NAME=<entity_name>
DATA_PATH=C:\ruta\a\tus\excels
DELAY_SECONDS=0.1
```

> **Importante:** `.env` está excluido del repositorio. Nunca subas tus credenciales.

## Uso

```bash
python send_events.py --table FACTURA
python send_events.py --table VENTA
python send_events.py --table ABONO
```

## Tablas soportadas

| Tabla    | Archivo Excel     |
|----------|-------------------|
| FACTURA  | factura.xlsx      |
| VENTA    | venta.xlsx        |
| ABONO    | abono.xlsx        |

Los archivos Excel deben estar en la carpeta definida por `DATA_PATH`.

"""
Configuración cargada desde variables de entorno (archivo `.env`).

Variables esperadas:
    EVENTHUB_CONNECTION_STR  Cadena de conexión del Eventstream de Fabric
                             (Custom endpoint, protocolo Azure Event Hubs).
    EVENTHUB_NAME            Nombre del Event Hub / entidad destino.
    DELAY_SECONDS            Pausa (en segundos) entre envíos individuales.
    DEMO_CONTROLLERS         Lista de IDs de controladores (inversores/plantas)
                             separados por coma. Cada controlador genera un
                             mensaje independiente en cada envío.
"""

import os

from dotenv import load_dotenv

# Carga las variables definidas en el archivo .env (si existe).
load_dotenv()

# --- Conexión al Eventstream de Fabric -------------------------------------
CONNECTION_STR: str = os.environ["EVENTHUB_CONNECTION_STR"]
EVENTHUB_NAME: str = os.environ["EVENTHUB_NAME"]

# --- Parámetros de envío ---------------------------------------------------
# Pequeña pausa entre envíos consecutivos para no saturar el endpoint.
DELAY_SECONDS: float = float(os.getenv("DELAY_SECONDS", "0.1"))

# Identificadores de los controladores simulados (uno por inversor/planta).
# Se pueden sobreescribir desde el .env separados por coma.
DEMO_CONTROLLERS: list[int] = [
    int(x)
    for x in os.getenv(
        "DEMO_CONTROLLERS",
        "1981000001,1981000002,1981000003",
    ).split(",")
]

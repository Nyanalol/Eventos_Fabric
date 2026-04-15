from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

CONNECTION_STR: str = os.environ["EVENTHUB_CONNECTION_STR"]
EVENTHUB_NAME: str = os.environ["EVENTHUB_NAME"]

BASE_PATH: Path = Path(os.getenv("DATA_PATH", r"C:\EventHub"))
DELAY_SECONDS: float = float(os.getenv("DELAY_SECONDS", "0.1"))

# Controladores (inversores/plantas) para el modo demo
# Separados por coma en la variable de entorno, ej: 1981000001,1981000002
DEMO_CONTROLLERS: list[int] = [
    int(x)
    for x in os.getenv("DEMO_CONTROLLERS", "1981000001,1981000002,1981000003").split(",")
]

SOURCES: dict[str, str] = {
    "FACTURA": "factura.xlsx",
    "VENTA": "venta.xlsx",
    "ABONO": "abono.xlsx",
}

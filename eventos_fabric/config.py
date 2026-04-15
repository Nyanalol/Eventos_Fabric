from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

CONNECTION_STR: str = os.environ["EVENTHUB_CONNECTION_STR"]
EVENTHUB_NAME: str = os.environ["EVENTHUB_NAME"]

BASE_PATH: Path = Path(os.getenv("DATA_PATH", r"C:\EventHub"))
DELAY_SECONDS: float = float(os.getenv("DELAY_SECONDS", "0.1"))

SOURCES: dict[str, str] = {
    "FACTURA": "factura.xlsx",
    "VENTA": "venta.xlsx",
    "ABONO": "abono.xlsx",
}

import json
import time

import pandas as pd
from azure.eventhub import EventData, EventHubProducerClient

from .config import BASE_PATH, CONNECTION_STR, DELAY_SECONDS, EVENTHUB_NAME, SOURCES
from .serializer import to_json_value


def send_table(table_name: str) -> None:
    """Lee un archivo Excel y envía cada fila como un evento JSON al Eventstream de Fabric."""
    excel_path = BASE_PATH / SOURCES[table_name]

    if not excel_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {excel_path}")

    df = pd.read_excel(excel_path)
    if df.empty:
        raise ValueError(f"El archivo no tiene filas: {excel_path}")

    producer = EventHubProducerClient.from_connection_string(
        conn_str=CONNECTION_STR,
        eventhub_name=EVENTHUB_NAME,
    )

    print(f"Leyendo archivo: {excel_path}")
    print(f"TableName={table_name} | Filas a enviar: {len(df)}")
    print(f"Campos: {', '.join(df.columns.astype(str).tolist())}")

    sent = 0
    try:
        for _, row in df.iterrows():
            row_data = {k: to_json_value(v) for k, v in row.to_dict().items()}
            payload = {"TableName": table_name, **row_data}

            event = EventData(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
            event.content_type = "application/json"

            producer.send_batch([event])
            sent += 1
            print(f"Enviado {sent}/{len(df)} de {table_name}")
            time.sleep(DELAY_SECONDS)

        print(f"Proceso completado. Eventos enviados: {sent}")
    finally:
        producer.close()

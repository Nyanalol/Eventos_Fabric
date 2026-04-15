import json
import time

import pandas as pd
from azure.eventhub import EventData, EventHubProducerClient

from .config import BASE_PATH, CONNECTION_STR, DELAY_SECONDS, DEMO_CONTROLLERS, EVENTHUB_NAME, SOURCES
from .generator import generate_events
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


def send_demo(count: int = 10) -> None:
    """Genera y envía eventos sintéticos en formato Solarig para demo.

    Cada iteración envía un mensaje por controlador (inversor/planta),
    donde cada mensaje es un array con las lecturas de todos sus sensores.
    """
    producer = EventHubProducerClient.from_connection_string(
        conn_str=CONNECTION_STR,
        eventhub_name=EVENTHUB_NAME,
    )

    print(f"Modo DEMO | Controladores: {DEMO_CONTROLLERS} | Iteraciones: {count}")

    sent = 0
    try:
        for i in range(count):
            events = generate_events(DEMO_CONTROLLERS)
            for event_data in events:
                # El formato es un array con un elemento, igual que el ejemplo del cliente
                payload = json.dumps([event_data], ensure_ascii=False).encode("utf-8")
                event = EventData(payload)
                event.content_type = "application/json"
                producer.send_batch([event])
            sent += 1
            print(
                f"Iteración {sent}/{count} | "
                f"{len(events)} mensajes enviados (1 por controlador)"
            )
            time.sleep(DELAY_SECONDS)

        print(f"Demo completada. Iteraciones enviadas: {sent}")
    finally:
        producer.close()

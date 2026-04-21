"""
Envío de eventos sintéticos al Eventstream de Microsoft Fabric.

Este módulo expone dos modos de uso:
    - send_demo:       envía un número fijo de iteraciones y termina.
    - send_continuous: envía eventos de forma periódica durante un tiempo dado.

En ambos casos, en cada envío se genera un mensaje JSON por cada controlador
(inversor/planta) configurado en `DEMO_CONTROLLERS`.
"""

import json
import math
import time
from datetime import datetime

from azure.eventhub import EventData, EventHubProducerClient

from .config import CONNECTION_STR, DELAY_SECONDS, DEMO_CONTROLLERS, EVENTHUB_NAME
from .generator import generate_events


def _build_producer() -> EventHubProducerClient:
    """Crea el cliente productor de Event Hubs a partir de la configuración."""
    return EventHubProducerClient.from_connection_string(
        conn_str=CONNECTION_STR,
        eventhub_name=EVENTHUB_NAME,
    )


def _send_event(producer: EventHubProducerClient, event_data: dict) -> None:
    """Serializa un evento a JSON y lo envía como un único mensaje.

    El payload se envuelve en un array de un único elemento para mantener el
    mismo formato que utiliza el cliente en producción.
    """
    payload = json.dumps([event_data], ensure_ascii=False).encode("utf-8")
    event = EventData(payload)
    event.content_type = "application/json"
    producer.send_batch([event])


def send_demo(count: int = 10) -> None:
    """Envía `count` iteraciones de eventos sintéticos y termina.

    En cada iteración se envía un mensaje por cada controlador definido en
    `DEMO_CONTROLLERS`. Pensado para pruebas puntuales o demos cortas.
    """
    producer = _build_producer()

    print(f"Modo DEMO | Controladores: {DEMO_CONTROLLERS} | Iteraciones: {count}")

    sent = 0
    try:
        for _ in range(count):
            events = generate_events(DEMO_CONTROLLERS)
            for event_data in events:
                _send_event(producer, event_data)
            sent += 1
            print(
                f"Iteración {sent}/{count} | "
                f"{len(events)} mensajes enviados (1 por controlador)"
            )
            time.sleep(DELAY_SECONDS)

        print(f"Demo completada. Iteraciones enviadas: {sent}")
    finally:
        producer.close()


def send_continuous(
    duration_minutes: int = 60,
    interval_seconds: int = 120,
    events_per_batch: int = 10,
) -> None:
    """Envía eventos sintéticos de forma continua durante un tiempo determinado.

    Args:
        duration_minutes: Tiempo total de ejecución en minutos.
        interval_seconds: Segundos entre cada envío.
        events_per_batch: Número de eventos por envío. Se reparten de forma
                          cíclica entre los controladores configurados.
    """
    producer = _build_producer()

    end_time = time.time() + duration_minutes * 60
    total_batches = math.ceil((duration_minutes * 60) / interval_seconds)

    print(
        f"Modo CONTINUO | Duración: {duration_minutes} min | "
        f"Intervalo: {interval_seconds} s | Eventos/envío: {events_per_batch} | "
        f"Controladores: {DEMO_CONTROLLERS}"
    )
    print(f"Envíos estimados: ~{total_batches}")

    batch_num = 0
    try:
        while time.time() < end_time:
            batch_num += 1
            remaining = max(0, int(end_time - time.time()))
            ts = datetime.now().strftime("%H:%M:%S")
            print(
                f"\n[Envío {batch_num}] {ts} | "
                f"Tiempo restante: {remaining // 60}m {remaining % 60}s"
            )

            # Reparte cíclicamente los controladores hasta completar el batch.
            controllers = (
                DEMO_CONTROLLERS
                * math.ceil(events_per_batch / len(DEMO_CONTROLLERS))
            )[:events_per_batch]

            events = generate_events(controllers)
            for event_data in events:
                _send_event(producer, event_data)

            print(f"  {len(events)} eventos enviados")

            # Espera hasta el siguiente ciclo o hasta que expire el tiempo total.
            next_send = time.time() + interval_seconds
            while time.time() < next_send and time.time() < end_time:
                time.sleep(1)

        print(f"\nModo continuo finalizado. Total de envíos: {batch_num}")
    except KeyboardInterrupt:
        print(f"\nInterrumpido por el usuario. Envíos realizados: {batch_num}")
    finally:
        producer.close()

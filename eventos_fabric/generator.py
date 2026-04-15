"""
Generador de eventos sintéticos en formato Solarig para demo.

Simula lecturas de sensores de plantas solares fotovoltaicas:
  - Cada "controlador" representa un inversor/planta
  - Cada "tag" representa un sensor (potencia, irradiancia, temperatura, etc.)
  - Los valores varían aleatoriamente dentro de rangos realistas
"""

import random
from datetime import datetime, timezone
from typing import Any

# (NodeID, valor_min, valor_max, Datatype OPC-UA)
# Datatype 8 = Double/Float en OPC-UA
_NODE_DEFINITIONS: list[tuple[int, float, float, int]] = [
    (1800, 0.0,    5000.0, 8),   # Potencia AC (kW)
    (1801, 0.0,    5200.0, 8),   # Potencia DC (kW)
    (1802, 0.0,    1200.0, 8),   # Irradiancia global (W/m²)
    (1803, -5.0,   85.0,  8),    # Temperatura módulo (°C)
    (1804, -5.0,   45.0,  8),    # Temperatura ambiente (°C)
    (1805, 0.0,  25000.0, 8),    # Energía diaria acumulada (kWh)
    (1806, 49.5,   50.5,  8),    # Frecuencia de red (Hz)
    (1807, 220.0, 240.0,  8),    # Tensión de red (V)
    (1808, 0.0,    100.0, 8),    # Performance Ratio (%)
    (1809, 0.0,   1000.0, 8),    # Corriente DC (A)
]


def _build_tag(node_id: int, min_val: float, max_val: float, datatype: int) -> dict[str, Any]:
    value = round(random.uniform(min_val, max_val), 2)
    return {
        "NodeID": node_id,
        "sNodeID": str(node_id),
        "value": value,
        "Datatype": datatype,
    }


def generate_event(controller_id: int) -> dict[str, Any]:
    """Genera un evento completo para un controlador dado."""
    tags = [
        _build_tag(nid, mn, mx, dt)
        for nid, mn, mx, dt in _NODE_DEFINITIONS
    ]
    return {
        "ControllerID": controller_id,
        "sControllerID": str(controller_id),
        "Quality": 0,
        "TimeStamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "Tags": tags,
    }


def generate_events(controller_ids: list[int]) -> list[dict[str, Any]]:
    """Genera un evento por cada controlador de la lista."""
    return [generate_event(cid) for cid in controller_ids]

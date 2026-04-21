"""
Punto de entrada CLI para el envío de eventos sintéticos al Eventstream
de Microsoft Fabric.

Modos disponibles:
  --demo        Envía un número fijo de iteraciones y termina.
  --continuous  Envía eventos de forma periódica durante un tiempo dado.

Ejemplos de uso:
  python send_events.py --demo
  python send_events.py --demo --count 20
  python send_events.py --continuous
  python send_events.py --continuous --duration 60 --interval 10 --events 10
"""

import argparse
import sys

from eventos_fabric.sender import send_continuous, send_demo


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Envía eventos JSON sintéticos al Eventstream de Microsoft Fabric."
        )
    )

    # --- Modo de ejecución (mutuamente excluyentes) ------------------------
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--demo",
        action="store_true",
        help="Modo demo: envía un número fijo de iteraciones y termina.",
    )
    mode.add_argument(
        "--continuous",
        action="store_true",
        help="Modo continuo: envía eventos durante un tiempo determinado.",
    )

    # --- Parámetros del modo demo -----------------------------------------
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="Número de iteraciones en modo demo (default: 10).",
    )

    # --- Parámetros del modo continuo -------------------------------------
    parser.add_argument(
        "--duration",
        type=int,
        default=60,
        help="Duración del modo continuo en minutos (default: 60).",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=120,
        help="Segundos entre cada envío en modo continuo (default: 120).",
    )
    parser.add_argument(
        "--events",
        type=int,
        default=10,
        help="Eventos por envío en modo continuo (default: 10).",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.continuous:
        send_continuous(args.duration, args.interval, args.events)
    elif args.demo:
        send_demo(args.count)
    else:
        # No debería ocurrir gracias al grupo mutuamente excluyente.
        print("Error: debes indicar --demo o --continuous", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

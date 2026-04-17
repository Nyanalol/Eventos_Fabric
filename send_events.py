# Uso:
#   python send_events.py --table ABONO
#   python send_events.py --demo
#   python send_events.py --demo --count 20
#   python send_events.py --continuous
#   python send_events.py --continuous --duration 60 --interval 120 --events 10

import argparse

from eventos_fabric.config import SOURCES
from eventos_fabric.sender import send_continuous, send_demo, send_table


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Envía eventos JSON a Fabric (Eventstream) desde archivos Excel o en modo demo."
    )
    parser.add_argument(
        "--table",
        choices=sorted(SOURCES.keys()),
        required=False,
        help="Tabla a enviar: FACTURA | VENTA | ABONO",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Modo demo: genera eventos sintéticos de planta solar (sin necesidad de Excel).",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="Número de iteraciones en modo demo (default: 10).",
    )
    parser.add_argument(
        "--continuous",
        action="store_true",
        help="Modo continuo: envía eventos durante un tiempo determinado.",
    )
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
    elif args.table:
        send_table(args.table)
    else:
        import sys
        print("Error: debes indicar --table <TABLA> o --demo", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

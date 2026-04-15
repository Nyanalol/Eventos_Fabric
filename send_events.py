# Uso: python send_events.py --table ABONO

import argparse

from eventos_fabric.config import SOURCES
from eventos_fabric.sender import send_table


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Envía eventos JSON a Fabric (Eventstream) desde archivos Excel."
    )
    parser.add_argument(
        "--table",
        choices=sorted(SOURCES.keys()),
        required=True,
        help="Tabla a enviar: FACTURA | VENTA | ABONO",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    send_table(args.table)


if __name__ == "__main__":
    main()

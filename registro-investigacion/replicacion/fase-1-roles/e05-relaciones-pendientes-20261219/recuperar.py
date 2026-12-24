#!/usr/bin/env python3
"""La paginación automática está suspendida tras la revisión de títulos de PR-12.

No se realizan llamadas a proveedores desde este archivo. Una continuación requiere
revisión humana de la página precedente y un recibo actualizado antes de avanzar cursor.
"""
import sys

if __name__ == "__main__":
    sys.stderr.write(
        "Paginación suspendida: revisar manualmente la página previa y registrar su cribado "
        "antes de autorizar cualquier consulta siguiente. No se llamó a ningún proveedor.\n"
    )
    raise SystemExit(2)

import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Uso: python listqq.py <archivo.txt>")
    sys.exit(1)

ruta = Path(sys.argv[1])

if not ruta.is_file():
    print("Archivo no encontrado")
    sys.exit(1)

tabla = []

with ruta.open("r", encoding="utf-8") as archivo:
    for numero, linea in enumerate(archivo):

        if numero == 0:
            continue

        partes = linea.strip().split(maxsplit=4)

        if len(partes) != 5:
            continue

        registro = {
            "cola": partes[0],
            "mensajes_listos": partes[1],
            "sin_confirmar": partes[2],
            "consumidores": partes[3],
            "edad_mensaje_mas_antiguo": partes[4]
        }

        tabla.append(registro)


for registro in tabla:
    if (
        (int(registro["mensajes_listos"]) > 0
         and int(registro["consumidores"]) == 0)

        or

        (registro["cola"] in (
            "q.facturacion.electronica.dlq",
            "q.informes.internos.dlq"
        )
         and int(registro["mensajes_listos"]) > 100)
    ):
        print(f"\nCola: {registro['cola']}")
        print(f"{registro['mensajes_listos']} mensajes listos")
        print(f"{registro['sin_confirmar']} sin confirmar")
        print(f"{registro['consumidores']} consumidores")
        print(f"{registro['edad_mensaje_mas_antiguo']} mensaje mas antiguo")

    else:
        print("No se encontraron registros.")

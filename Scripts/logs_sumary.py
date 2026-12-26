import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from enmascarar import enmascarar

if len(sys.argv) != 2:
    print("Uso: python main.py <archivo.log>")
    sys.exit(1)

ruta = Path(sys.argv[1])

#Saco la funcion para pruebas
#def enmascarar(mensaje):
#    patrones = [

#        (r'(?i)(paciente_id=)(\S+)'),
#        (r'(?i)(nombre=")([^"]*)(")'),
#        (r'(?i)(dx=)(.*?)(?=\s+\w+=|$)'),
#        (r'(?i)(valor=)(\S+)'),
#    ]


#    for patron in patrones:
#        mensaje = re.sub(
#            patron,
#            lambda m: '*' * len(m.group()),
#           mensaje
#        )

#    return mensaje


tabla = []
primer_registro = {
    "DEBUG": None,
    "INFO": None,
    "WARN": None,
    "ERROR": None,
    "FATAL": None
}
conteo = {
    "DEBUG": 0,
    "INFO": 0,
    "WARN": 0,
    "ERROR": 0,
    "FATAL": 0
}

if not ruta.is_file():
    print("Error: el archivo no existe")
    sys.exit(1)

with ruta.open("r", encoding="utf-8") as archivo:
    for linea in archivo:
        partes = linea.split(maxsplit=4)
        if len(partes) == 5:
            registro = {
                "fecha": partes[0],
                "hora": partes[1],
                "zona_horaria": partes[2],
                "nivel": partes[3],
                "mensaje": partes[4]
            }

            tabla.append(registro)


for registro in tabla:
    nivel = registro["nivel"]

    if nivel in primer_registro and primer_registro[nivel] is None:
        primer_registro[nivel] = registro

    if nivel in conteo:
        conteo[nivel] += 1

for nivel, registro in primer_registro.items():

    if registro is not None:
        mensaje = enmascarar(registro["mensaje"])
        fecha_hora = datetime.strptime(
            f"{registro['fecha']} {registro['hora']}",
            "%Y-%m-%d %H:%M:%S"
        )

        fecha_hora = fecha_hora.replace(
            tzinfo=ZoneInfo(registro["zona_horaria"])
        )

        hora_colombia = fecha_hora.astimezone(
            ZoneInfo("America/Bogota")
        )

        print(f"\nPrimer registro {nivel}:")
        print("UTC:", fecha_hora)
        print("Colombia:", hora_colombia)
        print("Mensaje:", mensaje)

    else:
        print(f"No se encontraron registros {nivel}.")

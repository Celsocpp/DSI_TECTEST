import csv
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Uso: python analizar_bots.py <archivo.csv>")
    sys.exit(1)

ruta = Path(sys.argv[1])

if not ruta.is_file():
    print("El archivo no existe")
    sys.exit(1)

tabla = []

with open(ruta, "r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        tabla.append(fila)

#print(f"Registros encontrados: {len(tabla)}")

# Agrupar registros por bot
bots = {}

for fila in tabla:
    nombre = fila["bot"]

    if nombre not in bots:
        bots[nombre] = []

    bots[nombre].append(fila)

# Mostrar registros

#for nombre, registros in bots.items():

#    print(f"\n{'=' * 50}")
#    print(f"BOT: {nombre}")
#    print(f"{'=' * 50}")

#    for i, registro in enumerate(registros, start=1):

#       print(f"\nRegistro de {registro['fecha']}")
#        print(f"Cliente: {registro['cliente']}")
#        print(f"Nivel: {registro['nivel_servicio']}")
#        print(f"Ejecuciones esperadas: {registro['ejecuciones_esperadas']}")
#        print(f"Ejecuciones realizadas: {registro['ejecuciones_ok']}")
#       print(f"Ejecuciones fallidas: {registro['ejecuciones_error']}")
#        print(f"Tasa de éxito: {registro['tasa_exito']}")
#        print(f"Duración promedio: {registro['duracion_promedio_min']}")


for nombre, registros in bots.items():

    if len(registros) < 3:
        continue

    duraciones = []
    promedio3 = 0

    for i, registro in enumerate(registros, start=1):
        if i<=3:
            duraciones.append(float(registro["duracion_promedio_min"]))

    promedio3 = sum(duraciones)/len(duraciones)

    if float(registros[-1]["duracion_promedio_min"])>promedio3 * 1.5:
        print("\nLos siguientes son los bots cuya duración promedio del último día sube más de 50% frente al promedio de sus primeros tres días:")
        print(f"\n{nombre}")

print("\nEstos son los bots cuyo dias tienen una tasa de éxito por debajo de 100%, sin contar los días en que no se esperaba ninguna ejecución.")

for nombre, registros in bots.items():

     for i, registro in enumerate(registros, start=1):

         if (float(registro["tasa_exito"].replace("%", "")) <100) and (registro["ejecuciones_esperadas"]!=0):
            print(f"Bot: {nombre} el dia {i}")

"""Mide cuánto acierta el detector.

python evaluar.py              -> usa mensajes.csv (inventados)
python evaluar.py reales.csv   -> usa SMS reales
"""
import csv
import sys

from detector import analizar_mensaje

ALERTA = 25  # desde nivel MEDIO contamos que el detector avisó

ruta = sys.argv[1] if len(sys.argv) > 1 else "mensajes.csv"
with open(ruta, encoding="utf-8-sig") as archivo:
    mensajes = list(csv.DictReader(archivo))

estafas = [m for m in mensajes if m["tipo"] == "estafa"]
legitimos = [m for m in mensajes if m["tipo"] == "legitimo"]
dudosos = [m for m in mensajes if m["tipo"] == "dudoso"]  # no cuentan en el resultado


def avisa(mensaje):
    return analizar_mensaje(mensaje["mensaje"])["puntaje"] >= ALERTA


escapadas = [m for m in estafas if not avisa(m)]
falsas_alarmas = [m for m in legitimos if avisa(m)]

print(f"Estafas detectadas: {len(estafas) - len(escapadas)} de {len(estafas)}")
print(f"Falsas alarmas:     {len(falsas_alarmas)} de {len(legitimos)}")

print("\nESTAFAS QUE SE ESCAPARON")
for m in escapadas:
    print(" -", m["mensaje"])

print("\nMENSAJES LEGÍTIMOS QUE ACUSÓ")
for m in falsas_alarmas:
    print(" -", m["mensaje"])

if dudosos:
    print("\nDUDOSOS (sin contar)")
    for m in dudosos:
        print(f" - [{analizar_mensaje(m['mensaje'])['puntaje']}]", m["mensaje"])

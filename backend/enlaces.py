"""Analiza un enlace sin abrirlo nunca."""
import re
from urllib.parse import urlsplit

import tldextract
from rapidfuzz.distance import OSA

from marcas import ACORTADORES, GANCHOS, MARCAS

# Usa la lista de terminaciones que trae la librería, sin conectarse a internet
# ni guardar archivos (Vercel no lo permite).
extraer_partes = tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None)


def extraer(enlace):
    """Separa el dominio. Los navegadores leen "\\" como "/", así que aquí también."""
    return extraer_partes(enlace.replace("\\", "/"))


def dominio_real(enlace):
    partes = extraer(enlace)
    return f"{partes.domain}.{partes.suffix}".lower()


def tiene_gancho(nombre, marca):
    """'bnseguro' es 'bn' + 'seguro': la marca pegada a una palabra gancho."""
    return any(nombre in (marca + gancho, gancho + marca) for gancho in GANCHOS)


def se_parece(dominio, oficial):
    """¿Hay un solo cambio (letra de más, de menos, distinta o intercambiada)?"""
    nombre, _, terminacion = dominio.partition(".")
    nombre_oficial, _, terminacion_oficial = oficial.partition(".")
    if OSA.distance(nombre, nombre_oficial) != 1:
        return False
    # Con nombres cortos hay muchas coincidencias por casualidad,
    # así que ahí también exigimos la misma terminación.
    return len(nombre_oficial) >= 5 or terminacion == terminacion_oficial


def revisar_marca(enlace):
    """Devuelve (resultado, marca): 'oficial', 'imitacion' o 'sin_marca'."""
    dominio = dominio_real(enlace)

    # 1. ¿Es el dominio oficial de alguna marca?
    for marca, datos in MARCAS.items():
        if dominio in datos["oficiales"]:
            return "oficial", marca

    # Solo el Estado puede usar .gob.pe: así no acusamos a otras entidades reales.
    if dominio.endswith(".gob.pe"):
        return "oficial", "Estado"

    # 2. No es oficial. ¿Usa el nombre de una marca?
    palabras = set(re.split(r"[.\-]", extraer(enlace).fqdn.lower()))
    for marca, datos in MARCAS.items():
        if palabras & datos["nombres"]:
            return "imitacion", marca

    # 3. ¿Lleva la marca pegada a un gancho, o se parece a un dominio oficial?
    nombre = dominio.partition(".")[0]
    for marca, datos in MARCAS.items():
        if any(tiene_gancho(nombre, n) for n in datos["nombres"]):
            return "imitacion", marca
        if any(se_parece(dominio, oficial) for oficial in datos["oficiales"]):
            return "imitacion", marca

    return "sin_marca", None


def tiene_arroba(enlace):
    """¿Hay una @ antes de la primera '/'? Lo de su izquierda es solo un disfraz."""
    if "://" not in enlace:
        enlace = "https://" + enlace
    return "@" in urlsplit(enlace).netloc


def analizar_enlace(enlace):
    """Devuelve una lista de (señal, explicación)."""
    señales = []
    dominio = dominio_real(enlace)

    resultado, marca = revisar_marca(enlace)
    if resultado == "imitacion":
        señales.append(
            ("imitacion", f"Imita a {marca}, pero su dominio real es {dominio}")
        )

    if dominio in ACORTADORES:
        señales.append(("acortado", "Es un enlace acortado: no se ve a dónde lleva"))

    if tiene_arroba(enlace):
        señales.append(
            ("arroba", f"Usa una @ para engañar: en realidad lleva a {dominio}")
        )

    return señales


def desarmar(enlace):
    """Parte el enlace para mostrar cuál es la web real y qué es un disfraz.

    'https://viabcp.com@malo.top/login' -> 'https://' resto, 'viabcp.com@' disfraz,
    'malo.top' real, '/login' resto. Al unir las partes sale el enlace original.
    """
    # Tres trozos: "https://", la dirección (hasta la primera /, \, ? o #) y lo demás.
    inicio, direccion, final = re.match(
        r"((?:[\w+.\-]+:)?[/\\]{2})?([^/\\?#]*)(.*)", enlace, re.DOTALL
    ).groups(default="")

    dominio = dominio_real(enlace)
    antes, encontrado, despues = direccion.lower().rpartition(dominio)
    corte = len(antes)
    previo = direccion[:corte]  # lo que va antes del dominio real

    # Es disfraz si tiene una @ o el nombre de una marca. "www." no lo es.
    palabras = set(re.split(r"[.\-]", previo.lower()))
    usa_marca = any(palabras & datos["nombres"] for datos in MARCAS.values())
    tipo_previo = "disfraz" if "@" in previo or usa_marca else "resto"

    partes = [
        (inicio, "resto"),
        (previo, tipo_previo),
        (direccion[corte:corte + len(encontrado)], "real"),
        (direccion[corte + len(encontrado):] + final, "resto"),
    ]
    return {
        "dominio": dominio,
        "acortado": dominio in ACORTADORES,
        "partes": [{"texto": texto, "tipo": tipo} for texto, tipo in partes if texto],
    }

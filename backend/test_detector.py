"""Pruebas del detector. Ejecutar desde backend/: python -m pytest"""
import csv
import unicodedata
from pathlib import Path

import pytest

from detector import analizar_mensaje
from enlaces import desarmar


def tipos(mensaje):
    """Los tipos de señal encontrados, por ejemplo {'urgencia', 'premio'}."""
    fragmentos = analizar_mensaje(mensaje)["fragmentos"]
    return {señal["tipo"] for f in fragmentos for señal in f["señales"]}


@pytest.mark.parametrize("mensaje", [
    "Si no confirma su clave perderá el acceso a su cuenta",
    "Si no actualiza sus datos, cerraremos su cuenta",
    "No espere más: confirme sus datos",
])
def test_pide_datos(mensaje):
    assert "pide_datos" in tipos(mensaje)


@pytest.mark.parametrize("mensaje", [
    "No compartas tu clave",
    "No debes compartir tu clave con nadie",
    "Tu clave es 000000. Nunca la compartas",
    "Si no compartiste tu código, ignora este mensaje",
])
def test_un_consejo_no_pide_datos(mensaje):
    assert "pide_datos" not in tipos(mensaje)


@pytest.mark.parametrize("mensaje, señal, puntaje", [
    ("viabcp.com@malo.top/login", "arroba", 50),
    ("viabcp.com@malo.top", "arroba", 50),
    (r"https://malo.top\@viabcp.com", "arroba", 50),
    (r"malo.top\@viabcp.com", "arroba", 50),
    ("a:viabcp-seguro.top", "imitacion", 60),
])
def test_enlaces_disfrazados(mensaje, señal, puntaje):
    assert señal in tipos(mensaje)
    assert analizar_mensaje(mensaje)["puntaje"] == puntaje


@pytest.mark.parametrize("correo", ["ana@gmail.com", "correo:ana@gmail.com"])
def test_un_correo_normal_no_suma(correo):
    assert analizar_mensaje(correo)["puntaje"] == 0


def mensajes_de_los_csv():
    mensajes = []
    for nombre in ("mensajes.csv", "reales.csv"):
        ruta = Path(__file__).parent / nombre
        with open(ruta, encoding="utf-8-sig") as archivo:
            mensajes += [fila["mensaje"] for fila in csv.DictReader(archivo)]
    return mensajes


@pytest.mark.parametrize("mensaje", mensajes_de_los_csv() + [
    "😀 Último\n\naviso:  pague en (bit.ly/abc) para recibir 🎁 su bono!!",
    "Ingresa a:viabcp-seguro.top\ty confirma tu clave",
    unicodedata.normalize("NFD", "Último aviso: este es mi número nuevo"),
    "   ",
])
def test_los_fragmentos_forman_el_mensaje_original(mensaje):
    fragmentos = analizar_mensaje(mensaje)["fragmentos"]
    assert "".join(f["texto"] for f in fragmentos) == mensaje


@pytest.mark.parametrize("enlace, real, disfraz", [
    ("https://viabcp.com@malo.top/login", "malo.top", "viabcp.com@"),
    ("https://viabcp.com.malo.top:8080/a?b=c@d.com", "malo.top", "viabcp.com."),
    ("HTTPS://YAPE.Soporte-Clientes.com", "Soporte-Clientes.com", "YAPE."),
    # Sin disfraz: "www." es normal, y aquí la imitación es el propio dominio.
    ("https://www.bcp-seguridad-pe.top/x", "bcp-seguridad-pe.top", ""),
    ("bit.ly/abc", "bit.ly", ""),
    # Los navegadores leen "\" como "/": esto lleva a malo.top, no a viabcp.com.
    (r"https://malo.top\@viabcp.com", "malo.top", ""),
])
def test_desarmar_un_enlace(enlace, real, disfraz):
    partes = desarmar(enlace)["partes"]
    assert "".join(p["texto"] for p in partes) == enlace
    assert "".join(p["texto"] for p in partes if p["tipo"] == "real") == real
    assert "".join(p["texto"] for p in partes if p["tipo"] == "disfraz") == disfraz


def test_solo_se_desarman_los_enlaces_sospechosos():
    mensaje = "Mira viabcp.com, bcp-x.top y otra vez bcp-x.top"
    enlaces = analizar_mensaje(mensaje)["enlaces"]
    assert [e["dominio"] for e in enlaces] == ["bcp-x.top"]

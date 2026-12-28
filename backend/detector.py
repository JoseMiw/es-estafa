"""Une el análisis de enlaces y de texto en un puntaje de 0 a 100."""
import re

from enlaces import analizar_enlace, desarmar, extraer, revisar_marca
from texto import analizar_texto

# Cuánto pesa cada señal. Más puntos = más raro en un mensaje legítimo.
PUNTOS = {
    "imitacion": 60,
    "arroba": 50,
    "codigo_ajeno": 45,
    "familiar": 40,
    "inversion_falsa": 40,
    "trabajo_falso": 35,
    "pago_previo": 35,
    "multa": 35,
    "pide_datos": 30,
    "premio": 25,
    "puntos": 25,
    "urgencia": 20,
    "acortado": 15,
}


# Una "palabra" es todo lo que va entre espacios. Pero si empieza con letras y dos
# puntos ("a:pagina.top"), "a:" se separa para poder ver el enlace. "https://" no.
PALABRA = r"[^\W\d_]+:(?=[^\s/])|\S+"


def es_correo(palabra):
    """'ana@gmail.com' es un correo; 'viabcp.com@malo.top' es un enlace disfrazado."""
    # Un correo no lleva "://" ni "\".
    if "@" not in palabra or "://" in palabra or "\\" in palabra:
        return False
    izquierda = palabra.partition("@")[0]
    partes = extraer(izquierda)
    parece_web = partes.domain and partes.suffix
    # Si antes de la @ hay una web con nombre de marca, es un disfraz.
    return not (parece_web and revisar_marca(izquierda)[0] != "sin_marca")


# Señales normales cuando el mensaje solo lleva a páginas oficiales.
NORMALES_EN_OFICIAL = {"pide_datos", "multa", "puntos"}


def separar_enlaces(mensaje):
    """Devuelve (enlaces, texto sin los enlaces, posiciones).

    Cada enlace es (enlace, inicio, fin). posiciones[i] dice en qué parte
    del mensaje original está la letra i del texto.
    """
    enlaces, palabras, posiciones = [], [], []
    for m in re.finditer(PALABRA, mensaje):
        palabra = m.group()
        limpia = palabra.strip(".,;:!?¡¿()\"'<>")
        partes = extraer(limpia)
        if partes.domain and partes.suffix and not es_correo(limpia):
            inicio = m.start() + palabra.index(limpia)
            enlaces.append((limpia, inicio, inicio + len(limpia)))
        else:
            palabras.append(palabra)
            # Las letras de la palabra y, además, el espacio que va después.
            posiciones.extend(range(m.start(), m.end() + 1))
    return enlaces, " ".join(palabras), posiciones


def fragmentar(mensaje, marcas):
    """Parte el mensaje en trozos y dice qué señales tiene cada uno.

    Cada marca es (tipo, explicación, inicio, fin).
    """
    # Cortamos donde empieza o termina alguna marca.
    cortes = {0, len(mensaje)}
    for _, _, inicio, fin in marcas:
        cortes |= {inicio, fin}
    cortes = sorted(cortes)

    fragmentos = []
    for desde, hasta in zip(cortes, cortes[1:]):
        señales = []
        for tipo, explicacion, inicio, fin in marcas:
            señal = {"tipo": tipo, "explicacion": explicacion}
            if inicio <= desde and hasta <= fin and señal not in señales:
                señales.append(señal)

        if fragmentos and fragmentos[-1]["señales"] == señales:
            fragmentos[-1]["texto"] += mensaje[desde:hasta]
        else:
            fragmentos.append({"texto": mensaje[desde:hasta], "señales": señales})
    return fragmentos


def nivel(puntaje):
    if puntaje >= 60:
        return "ALTO"
    if puntaje >= 25:
        return "MEDIO"
    if puntaje > 0:
        return "BAJO"
    return "SIN SEÑALES"


def analizar_mensaje(mensaje):
    enlaces, texto, posiciones = separar_enlaces(mensaje)

    señales = analizar_texto(texto)

    # Que una página oficial te pida ingresar tu clave o pagar una multa es normal.
    if enlaces and all(revisar_marca(e)[0] == "oficial" for e, _, _ in enlaces):
        señales = [s for s in señales if s[0] not in NORMALES_EN_OFICIAL]

    motivos = [(tipo, explicacion) for tipo, explicacion, _ in señales]
    marcas = [
        (tipo, explicacion, posiciones[inicio], posiciones[fin])
        for tipo, explicacion, tramos in señales
        for inicio, fin in tramos
    ]

    desarmados = []  # solo los enlaces sospechosos, sin repetir
    for enlace, inicio, fin in enlaces:
        señales_enlace = analizar_enlace(enlace)
        if señales_enlace and desarmar(enlace) not in desarmados:
            desarmados.append(desarmar(enlace))
        for tipo, explicacion in señales_enlace:
            motivos.append((tipo, explicacion))
            marcas.append((tipo, explicacion, inicio, fin))

    # Cada tipo de señal suma una sola vez, aunque se repita.
    tipos = {tipo for tipo, _ in motivos}
    puntaje = min(100, sum(PUNTOS[tipo] for tipo in tipos))

    return {
        "puntaje": puntaje,
        "nivel": nivel(puntaje),
        "motivos": [explicacion for _, explicacion in motivos],
        "fragmentos": fragmentar(mensaje, marcas),
        "enlaces": desarmados,
    }


if __name__ == "__main__":
    pruebas = [
        "BCP: su cuenta fue bloqueada. Verifique sus datos en bcp-seguridad-pe.top",
        "¡Ganaste un bono! Reclámalo aquí: https://bit.ly/abc123",
        "Hola mamá, se me malogró el celular. Este es mi nuevo número, escríbeme.",
        "Último aviso: su recibo de luz vence mañana.",
        "Tu código de verificación es 482913. No compartas tu código con nadie.",
        "Consulta tu RUC en https://www.sunat.gob.pe",
        "Hola, ¿a qué hora nos vemos mañana?",
    ]
    for mensaje in pruebas:
        r = analizar_mensaje(mensaje)
        print(f"[{r['puntaje']:>3}] {r['nivel']:<11} {mensaje}")
        for motivo in r["motivos"]:
            print("        -", motivo)

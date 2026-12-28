"""Une el análisis de enlaces y de texto en un puntaje de 0 a 100."""
from enlaces import analizar_enlace, extraer, revisar_marca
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
    "pide_datos": 30,
    "premio": 25,
    "urgencia": 20,
    "acortado": 15,
}


def separar_enlaces(mensaje):
    """Devuelve (enlaces, texto sin los enlaces)."""
    enlaces, palabras = [], []
    for palabra in mensaje.split():
        limpia = palabra.strip(".,;:!?¡¿()\"'<>")
        es_correo = "@" in limpia and "://" not in limpia
        partes = extraer(limpia)
        if partes.domain and partes.suffix and not es_correo:
            enlaces.append(limpia)
        else:
            palabras.append(palabra)
    return enlaces, " ".join(palabras)


def nivel(puntaje):
    if puntaje >= 60:
        return "ALTO"
    if puntaje >= 25:
        return "MEDIO"
    if puntaje > 0:
        return "BAJO"
    return "SIN SEÑALES"


def analizar_mensaje(mensaje):
    enlaces, texto = separar_enlaces(mensaje)

    señales = analizar_texto(texto)

    # Que una página oficial te pida ingresar tu clave es normal.
    if enlaces and all(revisar_marca(e)[0] == "oficial" for e in enlaces):
        señales = [s for s in señales if s[0] != "pide_datos"]

    for enlace in enlaces:
        señales += analizar_enlace(enlace)

    # Cada tipo de señal suma una sola vez, aunque se repita.
    tipos = {tipo for tipo, _ in señales}
    puntaje = min(100, sum(PUNTOS[tipo] for tipo in tipos))

    return {
        "puntaje": puntaje,
        "nivel": nivel(puntaje),
        "motivos": [explicacion for _, explicacion in señales],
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

"""Busca señales de estafa en el texto de un mensaje."""
import re
import unicodedata

# Cada señal tiene: la explicación para la persona y los patrones que la activan.
# Los patrones van sin tildes y en minúsculas, igual que el texto ya limpio.
SEÑALES = {
    "familiar": (
        "Dice ser alguien cercano con un número nuevo",
        [r"\bnuevo numero\b", r"\bnumero nuevo\b", r"\bcambie de numero\b"],
    ),
    "trabajo_falso": (
        "Ofrece dinero fácil por un trabajo muy simple",
        [r"\bdando likes?\b", r"\bgan[ae] s/ ?[\d.,]+ (diarios|al dia|por dia)\b"],
    ),
    "inversion_falsa": (
        "Promete ganancias seguras: ninguna inversión real puede hacerlo",
        [r"\binviert\w+[^.]{0,30}\brecib", r"\bganancias? (segur|garantizad)a"],
    ),
    "codigo_ajeno": (
        "Quiere que le pases un código: podría robarte una cuenta",
        [r"\bpor error\b[^.]{0,20}\bcodigo\b", r"\bcodigo\b[^.]{0,30}\bpor error\b"],
    ),
    "urgencia": (
        "Te apura o te asusta para que no lo pienses",
        [
            r"\burgente",
            r"\binmediat",
            r"\bultimo aviso\b",
            r"\bhoy mismo\b",
            r"\ben (las proximas )?\d+ (horas|minutos)\b",
            r"\b(bloquead|suspendid)[oa]s?\b",
        ],
    ),
    "premio": (
        "Te ofrece un premio o dinero que no esperabas",
        [
            r"\bganaste\b",
            r"\bganador",
            r"\bsorteado",
            r"\b(tu|su) premio\b",  # "su premio" sí; "los premios de la oficina" no
            r"\bbonos?\b",
        ],
    ),
    "pide_datos": (
        "Te pide claves o datos personales",
        [
            # Una acción y, poco después, un dato delicado: "verifique sus datos".
            # (?<!no ) y (?<!nunca ) evitan consejos como "no comparta su clave".
            r"(?<!no )(?<!nunca )\b(ingres|verifi|confirm|actuali|envi|valid|compart)\w*"
            # Exige "tu/su": "sus datos" sí; "los datos de la factura" no.
            r"[^.]{0,30}\b(tus?|sus?) (clave|contrasena|datos|tarjeta|codigo|pin)\b",
        ],
    ),
    "pago_previo": (
        "Te pide pagar primero para recibir algo",
        [
            # (?:[^.]|\.\d) no pasa de una oración a otra, pero sí acepta "S/3.50".
            r"\b(pag|deposit|yape|transfier)\w*"
            r"(?:[^.]|\.\d){0,40}\b(liberar|recibir|reclamar|entregar?|envio)\b",
        ],
    ),
}


def limpiar(texto):
    """'¡Última Contraseña!' -> '¡ultima contrasena!'"""
    separado = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in separado if unicodedata.category(c) != "Mn")


def analizar_texto(texto):
    """Devuelve una lista de (señal, explicación)."""
    limpio = limpiar(texto)
    return [
        (señal, explicacion)
        for señal, (explicacion, patrones) in SEÑALES.items()
        if any(re.search(patron, limpio) for patron in patrones)
    ]

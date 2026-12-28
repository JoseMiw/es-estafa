"""Marcas que cubrimos: cómo se escriben y cuáles son sus dominios oficiales."""

MARCAS = {
    "BCP": {"nombres": {"bcp", "viabcp"}, "oficiales": {"viabcp.com"}},
    "BBVA": {"nombres": {"bbva"}, "oficiales": {"bbva.pe", "bbva.com"}},
    "Interbank": {"nombres": {"interbank"}, "oficiales": {"interbank.pe"}},
    "Scotiabank": {"nombres": {"scotiabank"}, "oficiales": {"scotiabank.com.pe", "scotiabank.com"}},
    "Banco de la Nación": {"nombres": {"bn"}, "oficiales": {"bn.com.pe"}},
    "Yape": {"nombres": {"yape"}, "oficiales": {"yape.com.pe"}},
    "Plin": {"nombres": {"plin"}, "oficiales": {"plin.pe"}},
    "SUNAT": {"nombres": {"sunat"}, "oficiales": {"sunat.gob.pe"}},
    "SAT": {"nombres": {"sat", "satlima"}, "oficiales": {"sat.gob.pe"}},
    "RENIEC": {"nombres": {"reniec"}, "oficiales": {"reniec.gob.pe"}},
    "Serpost": {"nombres": {"serpost"}, "oficiales": {"serpost.com.pe"}},
}

# Palabras que los estafadores suelen pegar al nombre de una marca.
GANCHOS = {
    "seguro", "seguridad", "premio", "premios", "bono", "bonos", "clave",
    "cuenta", "cuentas", "login", "peru", "pagos", "online", "verificar",
}

# Servicios que esconden el destino real de un enlace.
ACORTADORES = {
    "bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly", "ow.ly",
    "rebrand.ly", "shorturl.at", "goo.gl", "qrco.de",
}

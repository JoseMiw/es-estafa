# ¿Es estafa?

Pega un SMS, WhatsApp o enlace sospechoso y la web te dice si parece estafa **y por qué**. Está pensada para Perú: reconoce imitaciones de bancos, Yape, Plin, SUNAT, RENIEC y Serpost.

<img src="docs/captura.png" alt="Resultado de un mensaje que imita al BCP: 100 de 100, con las partes sospechosas subrayadas y el enlace separado en disfraz y web real" width="560">

## Qué hace

- **Subraya las partes sospechosas** del mensaje. Al tocarlas, explica el truco.
- **Desarma los enlaces:** en `https://viabcp.com@malo.top/login`, muestra que `viabcp.com@` es un disfraz y que la web real es `malo.top`.
- **Da un puntaje de 0 a 100** y un consejo sobre qué hacer.

## Cómo funciona

1. **Separa los enlaces del texto.**
2. **Busca señales en el texto** con reglas (expresiones regulares): urgencia, premios, pedido de claves, pagos por adelantado, falsos familiares, trabajos falsos, inversiones milagrosas y códigos ajenos.
3. **Revisa cada enlace** sin abrirlo: lo compara con los dominios oficiales de 10 marcas, y detecta acortadores y arrobas engañosas.
4. **Suma los puntos** de cada tipo de señal. Desde 25 es sospechoso y desde 60, muy probable estafa.

Usa reglas y no un modelo de inteligencia artificial, para que cada resultado se pueda explicar.

## Privacidad y seguridad

- No guarda los mensajes, porque pueden tener datos personales.
- Nunca visita los enlaces que analiza ni los muestra como enlaces que se puedan abrir.
- Nunca dice que un mensaje "es seguro": si no halla nada, dice "No encontramos señales".

## Qué tan bien acierta

Todavía no se puede afirmar cuánto acierta con estafas reales:

| Mensajes | Estafas detectadas | Falsas alarmas |
|---|---|---|
| 30 inventados, antes de ajustar las reglas | 10 de 15 | 3 de 15 |
| 7 SMS reales legítimos | Aún no hay estafas reales | 0 de 7 |

Después ajusté las reglas con esos mismos 30 mensajes y ahora los clasifica todos bien. Ese resultado no demuestra que funcione con mensajes nuevos, por eso no está en la tabla.

**Límites conocidos:**

- Solo conoce las 10 marcas de su lista.
- Algunos consejos legítimos, como "No le compartas a nadie tu clave", dan una falsa alarma.
- Una estafa escrita de una forma que las reglas no contemplan puede pasar sin señales.

## Tecnologías

- **Backend:** Python, FastAPI, tldextract y RapidFuzz
- **Frontend:** React, Vite y Tailwind CSS
- **Pruebas:** pytest

## Cómo ejecutarlo

Necesitas Python y Node.js. Probado en Windows con Python 3.14 y Node 24.

```bash
git clone https://github.com/JoseMiw/es-estafa.git
cd es-estafa
```

**Terminal 1, la API:**

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn api:app --reload
```

**Terminal 2, la web:**

```bash
cd frontend
npm install
npm run dev
```

Abre http://localhost:5173.

## Pruebas y evaluación

Desde `backend/`:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
python evaluar.py
python evaluar.py reales.csv
```

`pytest` comprueba que las reglas sigan funcionando. `evaluar.py` cuenta los aciertos y las falsas alarmas.

# ¿Es estafa?

Pega un SMS, WhatsApp o enlace sospechoso y la web te dice si parece estafa **y por qué**. Está pensada para Perú: reconoce imitaciones de bancos, Yape, Plin, SUNAT, RENIEC y Serpost.

**Prueba aquí: https://es-estafa-alpha.vercel.app**

## Qué hace

- **Subraya las partes sospechosas** del mensaje. Al tocarlas, explica el truco.
- **Desarma los enlaces:** en `https://viabcp.com@malo.top/login`, muestra que `viabcp.com@` es un disfraz y que la web real es `malo.top`.
- **Da un puntaje de 0 a 100** y un consejo sobre qué hacer.

## Cómo funciona

1. **Separa los enlaces del texto.**
2. **Busca señales en el texto** con reglas (expresiones regulares): urgencia, premios, pedido de claves, pagos por adelantado, falsos familiares, trabajos falsos, inversiones milagrosas, códigos ajenos, multas falsas y puntos por vencer.
3. **Revisa cada enlace** sin abrirlo: lo compara con los dominios oficiales de 11 marcas, y detecta acortadores y arrobas engañosas.
4. **Suma los puntos** de cada tipo de señal. Desde 25 es sospechoso y desde 60, muy probable estafa.

Usa reglas y no un modelo de inteligencia artificial, para que cada resultado se pueda explicar.

## Privacidad y seguridad

- No guarda los mensajes, porque pueden tener datos personales.
- Nunca visita los enlaces que analiza ni los muestra como enlaces que se puedan abrir.
- Nunca dice que un mensaje "es seguro": si no halla nada, dice "No encontramos señales".

## Qué tan bien acierta

**En la prueba final, con 10 estafas reales que no usé para ajustar las reglas, detectó 5 de 10.** En la primera prueba con estafas reales había detectado 1 de 10.

| Mensajes | Estafas detectadas | Falsas alarmas |
|---|---|---|
| 30 inventados, antes de ajustar las reglas | 10 de 15 | 3 de 15 |
| 17 reales, antes de mejorar las reglas | 1 de 10 | 0 de 7 |
| 10 estafas reales nuevas, con las reglas mejoradas | **5 de 10** | No se midió |

Después de la primera medición ajusté las reglas con esos mismos 30 mensajes, y ahora los clasifica todos bien. La prueba con mensajes reales mostró el problema: las reglas aprendieron las frases que yo inventé, no las que usan los estafadores (sobreajuste).

Las 10 estafas de la primera prueba real salen de noticias peruanas de 2023 a 2026; la fuente de cada una está en `backend/reales.csv`. De ellas, 6 son ofertas de trabajo falsas.

Con las reglas mejoradas detecta 9 de esas 10, pero ese número tampoco es una prueba justa, porque las mejoré mirando esos mismos mensajes.

Por eso busqué otras 10 (`backend/prueba_final.csv`) y las medí una sola vez, sin volver a tocar las reglas. Detectó las que imitaban el dominio de un banco o regalaban un bono. Se le escaparon las que piden un código de WhatsApp, un premio de supermercado, un falso retiro de EsSalud y un SMS del BCP con un enlace acortado.

Son pocos mensajes, así que el resultado es solo una idea aproximada.

**Límites conocidos:**

- Solo conoce las 11 marcas de su lista.
- Una oferta real de trabajo a medio tiempo puede dar una falsa alarma.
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
python evaluar.py prueba_final.csv
```

`pytest` comprueba que las reglas sigan funcionando. `evaluar.py` cuenta los aciertos y las falsas alarmas.

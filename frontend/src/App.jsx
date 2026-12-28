import { useState } from "react";

const EJEMPLO =
  "BCP: su cuenta fue bloqueada. Verifique sus datos en 24 horas: bcp-seguridad-pe.top";

export default function App() {
  const [mensaje, setMensaje] = useState("");
  const [resultado, setResultado] = useState(null);
  const [error, setError] = useState("");
  const [cargando, setCargando] = useState(false);

  async function revisar(texto) {
    setError("");
    setResultado(null);
    setCargando(true);
    try {
      const respuesta = await fetch("/api/analizar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mensaje: texto }),
      });
      if (!respuesta.ok) throw new Error();
      setResultado(await respuesta.json());
    } catch {
      setError("No pudimos revisar el mensaje. Inténtalo de nuevo en un momento.");
    } finally {
      setCargando(false);
    }
  }

  function enviar(evento) {
    evento.preventDefault(); // evita que el navegador recargue la página
    revisar(mensaje);
  }

  function probarEjemplo() {
    setMensaje(EJEMPLO);
    revisar(EJEMPLO);
  }

  return (
    <main className="mx-auto max-w-[640px] px-5 pt-12 pb-16">
      <h1 className="mb-3 text-[clamp(2.4rem,9vw,3.8rem)] leading-none font-bold tracking-[-0.035em]">
        ¿Es estafa?
      </h1>
      <p className="mb-7 max-w-[46ch] text-suave">
        Pega el SMS, WhatsApp o enlace que te llegó. Te decimos qué tiene de
        sospechoso y qué hacer.
      </p>

      <form onSubmit={enviar}>
        <label htmlFor="mensaje" className="mb-2 block font-semibold">
          Mensaje que recibiste
        </label>
        <textarea
          id="mensaje"
          value={mensaje}
          onChange={(evento) => setMensaje(evento.target.value)}
          maxLength={2000}
          required
          className="block min-h-[140px] w-full resize-y rounded-[20px] rounded-bl-[4px] border border-linea bg-white px-[18px] py-4"
        />
        <div className="mt-3.5 flex flex-wrap items-center gap-x-[18px] gap-y-2.5">
          <button
            disabled={cargando}
            className="rounded-full bg-tinta px-[26px] py-3 font-semibold text-white disabled:cursor-wait disabled:opacity-55"
          >
            Revisar mensaje
          </button>
          <button
            type="button"
            onClick={probarEjemplo}
            disabled={cargando}
            className="py-2 text-suave underline underline-offset-3 disabled:cursor-wait"
          >
            Probar con un ejemplo
          </button>
        </div>
      </form>

      <p role="alert" className="my-4 font-semibold text-alto">
        {error}
      </p>

      {/* aria-live: los lectores de pantalla leen el resultado cuando aparece. */}
      <div aria-live="polite">
        {resultado && (
          <p>
            {resultado.nivel}: {resultado.puntaje}/100
          </p>
        )}
      </div>

      <footer className="mt-9 text-[0.9rem] text-suave">
        No guardamos tu mensaje ni abrimos los enlaces. Esta herramienta puede
        equivocarse: ante la duda, llama a la entidad por su número oficial.
      </footer>
    </main>
  );
}

import { useState } from "react";

export default function MensajeSubrayado({ fragmentos }) {
  // Posición del trozo que la persona tocó, o null si no tocó ninguno.
  const [elegido, setElegido] = useState(null);

  function alPresionarTecla(evento, i) {
    if (evento.key === "Enter" || evento.key === " ") {
      evento.preventDefault(); // la barra espaciadora no debe mover la página
      setElegido(i);
    }
  }

  return (
    <div className="mb-6">
      <h3 className="mb-1.5 font-bold">Tu mensaje</h3>
      <p className="rounded-[20px] rounded-bl-[4px] bg-fondo px-[18px] py-4 text-[1.2rem] leading-loose wrap-anywhere whitespace-pre-wrap">
        {fragmentos.map((fragmento, i) =>
          fragmento.señales.length === 0 ? (
            <span key={i}>{fragmento.texto}</span>
          ) : (
            // Es un span y no un <button> para que una frase larga pueda
            // continuar en la línea siguiente. role y tabIndex lo hacen accesible.
            <span
              key={i}
              role="button"
              tabIndex={0}
              aria-pressed={elegido === i}
              onClick={() => setElegido(i)}
              onKeyDown={(evento) => alPresionarTecla(evento, i)}
              className={`cursor-pointer box-decoration-clone rounded-[4px] px-0.5 py-0.5 underline decoration-2 underline-offset-4 ${
                elegido === i
                  ? "bg-tinta text-white"
                  : "bg-marca decoration-alto"
              }`}
            >
              {fragmento.texto}
            </span>
          ),
        )}
      </p>

      <div className="mt-3 border-l-4 border-tinta pl-4">
        {elegido === null ? (
          <p className="text-suave">Toca una parte subrayada para ver el truco.</p>
        ) : (
          fragmentos[elegido].señales.map((señal) => (
            <p key={señal.tipo} className="font-semibold wrap-anywhere">
              {señal.explicacion}
            </p>
          ))
        )}
      </div>
    </div>
  );
}

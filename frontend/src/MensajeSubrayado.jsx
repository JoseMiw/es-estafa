export default function MensajeSubrayado({ fragmentos }) {
  return (
    <div className="mb-6">
      <h3 className="mb-1.5 font-bold">Tu mensaje</h3>
      <p className="rounded-[20px] rounded-bl-[4px] bg-fondo px-[18px] py-4 text-[1.2rem] leading-loose wrap-anywhere whitespace-pre-wrap">
        {fragmentos.map((fragmento, i) =>
          fragmento.señales.length === 0 ? (
            <span key={i}>{fragmento.texto}</span>
          ) : (
            <span
              key={i}
              className="box-decoration-clone rounded-[4px] bg-marca px-0.5 py-0.5 underline decoration-alto decoration-2 underline-offset-4"
            >
              {fragmento.texto}
            </span>
          ),
        )}
      </p>
    </div>
  );
}

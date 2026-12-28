// Cada tipo de parte se distingue por algo más que el color.
const ESTILOS = {
  real: "rounded-[4px] bg-tinta px-1 py-0.5 font-bold text-white",
  disfraz: "text-alto line-through decoration-2",
  resto: "text-suave",
};

export default function EnlaceDesarmado({ enlace }) {
  const disfraz = enlace.partes.find((parte) => parte.tipo === "disfraz");

  return (
    <div className="mb-6">
      <h3 className="mb-1.5 font-bold">El enlace, por partes</h3>
      {/* Son span y no <a>: el enlace nunca se puede abrir desde aquí. */}
      <p className="text-[1.2rem] leading-loose wrap-anywhere">
        {enlace.partes.map((parte, i) => (
          <span key={i} className={ESTILOS[parte.tipo]}>
            {parte.texto}
          </span>
        ))}
      </p>
      <ul className="mt-1 list-disc pl-5 wrap-anywhere">
        {disfraz && (
          <li className="my-1">
            <strong>{disfraz.texto}</strong> es un disfraz: está ahí para
            confundirte.
          </li>
        )}
        <li className="my-1">
          La web real es <strong>{enlace.dominio}</strong>
          {enlace.acortado && ", un acortador que esconde a dónde te lleva"}.
        </li>
      </ul>
    </div>
  );
}

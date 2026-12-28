// Dónde empieza cada nivel. Son los mismos límites que usa detector.py.
const MARCAS = [
  { desde: 0, nombre: "Bajo" },
  { desde: 25, nombre: "Medio" },
  { desde: 60, nombre: "Alto" },
];

export default function Medidor({ puntaje, color }) {
  // aria-hidden: el título y el número ya le dicen lo mismo a un lector de pantalla.
  return (
    <div aria-hidden="true" className="mb-6">
      <div className="relative h-3 overflow-hidden rounded-full bg-linea">
        <div
          className={`h-full rounded-full motion-safe:animate-llenar ${color}`}
          style={{ width: `${puntaje}%` }}
        />
        {/* Una línea blanca separa cada nivel del anterior. */}
        {MARCAS.slice(1).map(({ desde }) => (
          <span
            key={desde}
            className="absolute inset-y-0 w-0.5 bg-white"
            style={{ left: `${desde}%` }}
          />
        ))}
      </div>
      <div className="relative mt-1 h-6 text-[0.9rem] text-suave">
        {MARCAS.map(({ desde, nombre }) => (
          <span key={desde} className="absolute" style={{ left: `${desde}%` }}>
            {nombre}
          </span>
        ))}
      </div>
    </div>
  );
}

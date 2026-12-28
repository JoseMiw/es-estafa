import { useEffect, useRef } from "react";
import EnlaceDesarmado from "./EnlaceDesarmado.jsx";
import Medidor from "./Medidor.jsx";
import MensajeSubrayado from "./MensajeSubrayado.jsx";

const NIVELES = {
  ALTO: {
    titulo: "Muy probable estafa",
    color: "bg-alto",
    consejo:
      "No abras el enlace, no respondas y no pagues. Si ya diste tus datos, llama ahora a tu banco al número que figura en tu tarjeta.",
  },
  MEDIO: {
    titulo: "Sospechoso",
    color: "bg-medio",
    consejo:
      "No hagas nada todavía. Comunícate con la persona o entidad por un número que ya conozcas, no por el del mensaje.",
  },
  BAJO: {
    titulo: "Algo que revisar",
    color: "bg-bajo",
    consejo:
      "Encontramos una señal leve, que también aparece en mensajes legítimos. Si no esperabas este mensaje, verifícalo antes de actuar.",
  },
  "SIN SEÑALES": {
    titulo: "No encontramos señales",
    color: "bg-nada",
    consejo:
      "Eso no garantiza que sea seguro. Si te pide dinero, claves o códigos, verifícalo por un canal oficial.",
  },
};

export default function Resultado({ datos }) {
  const { titulo, color, consejo } = NIVELES[datos.nivel];
  const tarjeta = useRef(null);

  // Al aparecer, baja la pantalla hasta el resultado si no se ve.
  useEffect(() => {
    tarjeta.current.scrollIntoView({ block: "nearest" });
  }, []);

  return (
    <section
      ref={tarjeta}
      className="mt-8 overflow-hidden rounded-[20px] bg-white"
    >
      <div
        className={`flex items-center justify-between gap-4 px-6 py-5 text-white ${color}`}
      >
        <h2 className="text-2xl leading-tight font-bold">{titulo}</h2>
        <div className="text-[2.4rem] leading-none font-bold whitespace-nowrap tabular-nums">
          {datos.puntaje}
          <small className="text-[0.95rem] font-normal">/100</small>
        </div>
      </div>

      <div className="px-6 pt-5 pb-6">
        <Medidor puntaje={datos.puntaje} color={color} />
        {datos.motivos.length > 0 && (
          <>
            <MensajeSubrayado fragmentos={datos.fragmentos} />
            {datos.enlaces.map((enlace, i) => (
              <EnlaceDesarmado key={i} enlace={enlace} />
            ))}
            <h3 className="mb-1.5 font-bold">Por qué</h3>
            {/* React escribe {motivo} como texto: no puede ejecutar código aquí. */}
            <ul className="mb-5 list-disc pl-5">
              {datos.motivos.map((motivo, i) => (
                <li key={i} className="my-1 wrap-anywhere">
                  {motivo}
                </li>
              ))}
            </ul>
          </>
        )}
        <h3 className="mb-1.5 font-bold">Qué hacer</h3>
        <p>{consejo}</p>
      </div>
    </section>
  );
}

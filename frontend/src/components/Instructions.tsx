import { Vote } from "lucide-react";

export function Instructions() {
  return (
    <section
      className="mx-auto max-w-3xl px-4 pb-10"
      aria-labelledby="instrucciones-heading"
    >
      <div className="flex flex-col gap-4 rounded-2xl border border-white/10 bg-gradient-to-br from-slate-900/80 to-slate-900/40 p-6 shadow-glow backdrop-blur-sm sm:flex-row sm:items-center sm:gap-6">
        <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-cyan-500/20 to-fuchsia-500/20 text-cyan-400">
          <Vote className="h-6 w-6" aria-hidden />
        </div>
        <div>
          <h2
            id="instrucciones-heading"
            className="font-display text-lg font-semibold text-white"
          >
            Cómo funciona
          </h2>
          <p className="mt-1 text-slate-400">
            Las sesiones con más votos serán las seleccionadas para el programa.
            Marca todas las que te interesen y únete a la lista de espera con tu
            correo.
          </p>
        </div>
      </div>
    </section>
  );
}

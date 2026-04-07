export function Hero() {
  return (
    <header className="relative overflow-hidden px-4 pb-12 pt-16 sm:pb-16 sm:pt-20">
      <div
        aria-hidden
        className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_80%_50%_at_50%_-20%,rgba(56,189,248,0.22),transparent)]"
      />
      <div
        aria-hidden
        className="pointer-events-none absolute -right-32 top-1/4 h-72 w-72 rounded-full bg-fuchsia-600/20 blur-3xl"
      />
      <div
        aria-hidden
        className="pointer-events-none absolute -left-24 bottom-0 h-64 w-64 rounded-full bg-cyan-500/15 blur-3xl"
      />
      <div className="relative mx-auto max-w-4xl text-center">
        <p className="mb-4 inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-1.5 text-xs font-medium uppercase tracking-wider text-cyan-300/90">
          GymIA · Formación en Inteligencia Artificial
        </p>
        <h1 className="font-display text-4xl font-extrabold leading-tight tracking-tight text-white sm:text-5xl md:text-6xl">
          Domina la{" "}
          <span className="text-gradient">IA aplicada</span>
          <br className="hidden sm:block" /> y acelera tu carrera
        </h1>
        <p className="mx-auto mt-6 max-w-2xl text-lg text-slate-400 sm:text-xl">
          <span className="font-semibold text-slate-200">
            Tú eliges qué aprender.
          </span>{" "}
          Vota las sesiones que más te interesan; las más demandadas serán las
          que producimos primero.
        </p>
      </div>
    </header>
  );
}

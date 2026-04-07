import { Check } from "lucide-react";
import { SESSION_ITEMS } from "../data/sessions";

type Props = {
  selected: Set<string>;
  onToggle: (id: string) => void;
};

export function SessionGrid({ selected, onToggle }: Props) {
  return (
    <section
      className="mx-auto max-w-6xl px-4 pb-12"
      aria-labelledby="sesiones-heading"
    >
      <h2
        id="sesiones-heading"
        className="font-display mb-8 text-center text-2xl font-bold text-white sm:text-3xl"
      >
        Sesiones disponibles
      </h2>
      <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {SESSION_ITEMS.map(({ id, title, icon: Icon }) => {
          const isOn = selected.has(id);
          return (
            <li key={id}>
              <button
                type="button"
                onClick={() => onToggle(id)}
                className={[
                  "group relative flex w-full flex-col gap-4 rounded-2xl border p-5 text-left transition-all duration-200",
                  "hover:-translate-y-0.5 hover:border-cyan-500/40 hover:shadow-glow",
                  isOn
                    ? "border-cyan-400/50 bg-gradient-to-br from-cyan-950/40 to-indigo-950/30 shadow-glow"
                    : "border-white/10 bg-slate-900/50 hover:bg-slate-900/80",
                ].join(" ")}
                aria-pressed={isOn}
              >
                <div className="flex items-start justify-between gap-3">
                  <span
                    className={[
                      "flex h-11 w-11 items-center justify-center rounded-xl transition-colors",
                      isOn
                        ? "bg-cyan-500/20 text-cyan-300"
                        : "bg-white/5 text-slate-400 group-hover:text-cyan-300/90",
                    ].join(" ")}
                  >
                    <Icon className="h-5 w-5" aria-hidden />
                  </span>
                  <span
                    className={[
                      "flex h-7 w-7 shrink-0 items-center justify-center rounded-lg border text-xs font-semibold transition-all",
                      isOn
                        ? "border-cyan-400/60 bg-cyan-500/20 text-cyan-200"
                        : "border-white/10 bg-white/5 text-slate-500 group-hover:border-white/20",
                    ].join(" ")}
                  >
                    {isOn ? (
                      <Check className="h-4 w-4" aria-hidden />
                    ) : (
                      <span className="sr-only">No seleccionada</span>
                    )}
                  </span>
                </div>
                <span className="font-display text-base font-semibold leading-snug text-white">
                  {title}
                </span>
                <span
                  className={[
                    "mt-auto inline-flex w-fit items-center rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors",
                    isOn
                      ? "bg-cyan-500/20 text-cyan-200"
                      : "bg-white/5 text-slate-400 group-hover:bg-white/10 group-hover:text-slate-300",
                  ].join(" ")}
                >
                  {isOn ? "Me interesa ✓" : "Me interesa"}
                </span>
              </button>
            </li>
          );
        })}
      </ul>
    </section>
  );
}

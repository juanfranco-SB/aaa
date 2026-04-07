import { Loader2, Mail, Send } from "lucide-react";

type Props = {
  email: string;
  onEmailChange: (v: string) => void;
  hasSelection: boolean;
  canSubmit: boolean;
  loading: boolean;
  onSubmit: (e: React.FormEvent) => void;
};

export function VoteForm({
  email,
  onEmailChange,
  hasSelection,
  canSubmit,
  loading,
  onSubmit,
}: Props) {
  const active = hasSelection;

  return (
    <section
      className="mx-auto max-w-lg px-4 pb-20"
      aria-labelledby="form-heading"
    >
      <h2 id="form-heading" className="sr-only">
        Lista de espera
      </h2>
      <form
        onSubmit={onSubmit}
        className={[
          "rounded-2xl border p-6 transition-all duration-300",
          active
            ? "border-cyan-500/30 bg-gradient-to-b from-slate-900/90 to-slate-950/90 shadow-glow-purple"
            : "border-white/5 bg-slate-900/30 opacity-60",
        ].join(" ")}
      >
        <label
          htmlFor="email"
          className={[
            "mb-2 flex items-center gap-2 text-sm font-medium",
            active ? "text-slate-200" : "text-slate-500",
          ].join(" ")}
        >
          <Mail className="h-4 w-4 shrink-0" aria-hidden />
          Correo electrónico
        </label>
        <input
          id="email"
          name="email"
          type="email"
          autoComplete="email"
          placeholder="tu@email.com"
          value={email}
          onChange={(e) => onEmailChange(e.target.value)}
          disabled={!active || loading}
          className={[
            "w-full rounded-xl border bg-slate-950/80 px-4 py-3 text-slate-100 placeholder:text-slate-600 outline-none transition-all",
            active
              ? "border-white/15 focus:border-cyan-500/50 focus:ring-2 focus:ring-cyan-500/25"
              : "cursor-not-allowed border-white/5",
          ].join(" ")}
        />
        {!active && (
          <p className="mt-2 text-xs text-slate-500">
            Selecciona al menos una sesión para activar el formulario.
          </p>
        )}
        <button
          type="submit"
          disabled={!canSubmit || loading}
          className={[
            "mt-6 flex w-full items-center justify-center gap-2 rounded-xl px-4 py-3.5 font-display text-sm font-bold transition-all",
            canSubmit && !loading
              ? "bg-gradient-to-r from-cyan-500 via-indigo-500 to-fuchsia-500 text-white shadow-glow hover:brightness-110 active:scale-[0.99]"
              : "cursor-not-allowed bg-slate-800 text-slate-500",
          ].join(" ")}
        >
          {loading ? (
            <>
              <Loader2 className="h-5 w-5 animate-spin" aria-hidden />
              Enviando…
            </>
          ) : (
            <>
              <Send className="h-5 w-5" aria-hidden />
              Votar y unirme a la lista de espera
            </>
          )}
        </button>
      </form>
    </section>
  );
}

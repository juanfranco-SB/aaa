import { useCallback, useMemo, useState } from "react";
import { Feedback } from "./components/Feedback";
import { Hero } from "./components/Hero";
import { Instructions } from "./components/Instructions";
import { SessionGrid } from "./components/SessionGrid";
import { VoteForm } from "./components/VoteForm";

function isValidEmail(value: string): boolean {
  const s = value.trim();
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s);
}

export default function App() {
  const [selected, setSelected] = useState<Set<string>>(() => new Set());
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(false);
  const [feedback, setFeedback] = useState<{
    type: "success" | "error";
    message: string;
  } | null>(null);

  const hasSelection = selected.size > 0;
  const canSubmit =
    hasSelection && isValidEmail(email) && !loading;

  const toggleSession = useCallback((id: string) => {
    setSelected((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }, []);

  const sesionesList = useMemo(() => Array.from(selected), [selected]);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!canSubmit) return;

    setLoading(true);
    setFeedback(null);

    try {
      const res = await fetch("/api/vote", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: email.trim(),
          sesiones: sesionesList,
        }),
      });

      const data = (await res.json().catch(() => ({}))) as {
        detail?: string | Array<{ msg?: string }>;
        message?: string;
      };

      if (res.ok) {
        setFeedback({
          type: "success",
          message:
            (typeof data.message === "string" && data.message) ||
            "¡Gracias! Tu voto y correo se registraron correctamente.",
        });
        setEmail("");
        setSelected(new Set());
      } else {
        let msg = "No se pudo completar el envío. Inténtalo de nuevo.";
        if (typeof data.detail === "string") msg = data.detail;
        else if (Array.isArray(data.detail) && data.detail[0]?.msg) {
          msg = String(data.detail[0].msg);
        } else if (typeof data.message === "string") msg = data.message;
        setFeedback({ type: "error", message: msg });
      }
    } catch {
      setFeedback({
        type: "error",
        message:
          "Error de conexión. Comprueba tu red o que el servidor esté activo.",
      });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen pb-8">
      <Hero />
      <Instructions />
      <SessionGrid selected={selected} onToggle={toggleSession} />
      <VoteForm
        email={email}
        onEmailChange={setEmail}
        hasSelection={hasSelection}
        canSubmit={canSubmit}
        loading={loading}
        onSubmit={handleSubmit}
      />
      <footer className="mx-auto max-w-6xl px-4 text-center text-xs text-slate-600">
        GymIA · Validación de demanda · {new Date().getFullYear()}
      </footer>
      <Feedback
        type={feedback?.type ?? null}
        message={feedback?.message ?? ""}
        onDismiss={() => setFeedback(null)}
      />
    </div>
  );
}

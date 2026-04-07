import { AlertCircle, CheckCircle2, X } from "lucide-react";

type Props = {
  type: "success" | "error" | null;
  message: string;
  onDismiss: () => void;
};

export function Feedback({ type, message, onDismiss }: Props) {
  if (!type) return null;

  const isOk = type === "success";

  return (
    <div
      role="alert"
      className={[
        "fixed bottom-6 left-1/2 z-50 flex w-[calc(100%-2rem)] max-w-md -translate-x-1/2 items-start gap-3 rounded-xl border p-4 shadow-xl backdrop-blur-md",
        isOk
          ? "border-emerald-500/40 bg-emerald-950/90 text-emerald-100"
          : "border-red-500/40 bg-red-950/90 text-red-100",
      ].join(" ")}
    >
      {isOk ? (
        <CheckCircle2 className="h-5 w-5 shrink-0 text-emerald-400" aria-hidden />
      ) : (
        <AlertCircle className="h-5 w-5 shrink-0 text-red-400" aria-hidden />
      )}
      <p className="flex-1 text-sm leading-relaxed">{message}</p>
      <button
        type="button"
        onClick={onDismiss}
        className="rounded-lg p-1 opacity-70 hover:bg-white/10 hover:opacity-100"
        aria-label="Cerrar"
      >
        <X className="h-4 w-4" />
      </button>
    </div>
  );
}

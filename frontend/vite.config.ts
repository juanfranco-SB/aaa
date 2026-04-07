import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

// Windows a veces devuelve WinError 10013 en 8080 (puerto ocupado o reservado).
// Por defecto el proxy apunta a 8000. Opcional: en frontend/.env.local → GYMIA_API_PROXY=http://127.0.0.1:8080
export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "");
  const apiProxyTarget =
    env.GYMIA_API_PROXY || "http://127.0.0.1:8000";

  return {
    plugins: [react()],
    server: {
      proxy: {
        "/api": {
          target: apiProxyTarget,
          changeOrigin: true,
        },
      },
    },
  };
});

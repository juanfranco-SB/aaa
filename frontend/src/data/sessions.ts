import type { LucideIcon } from "lucide-react";
import {
  Zap,
  Terminal,
  Bot,
  BarChart3,
  MessageSquare,
  Megaphone,
  TrendingUp,
  Table2,
  Users,
  Headphones,
  Smartphone,
  Rocket,
  Sparkles,
  GitBranch,
  Blocks,
  Lightbulb,
} from "lucide-react";

export type SessionItem = {
  id: string;
  title: string;
  icon: LucideIcon;
};

export const SESSION_ITEMS: SessionItem[] = [
  { id: "ia-productividad", title: "IA para Productividad", icon: Zap },
  {
    id: "prompt-engineering-avanzado",
    title: "Prompt Engineering Avanzado",
    icon: Terminal,
  },
  {
    id: "automatizacion-agentes",
    title: "Automatización con Agentes",
    icon: Bot,
  },
  {
    id: "ia-analisis-datos",
    title: "IA para Análisis de Datos",
    icon: BarChart3,
  },
  {
    id: "chatbots-inteligentes",
    title: "Chatbots Inteligentes",
    icon: MessageSquare,
  },
  { id: "ia-marketing", title: "IA para Marketing", icon: Megaphone },
  { id: "ia-ventas", title: "IA para Ventas", icon: TrendingUp },
  {
    id: "ia-excel-sheets",
    title: "IA en Excel y Sheets",
    icon: Table2,
  },
  {
    id: "ia-rrhh",
    title: "IA para Recursos Humanos",
    icon: Users,
  },
  {
    id: "ia-atencion-cliente",
    title: "IA para Atención al Cliente",
    icon: Headphones,
  },
  {
    id: "creacion-apps-ia",
    title: "Creación de Apps con IA",
    icon: Smartphone,
  },
  {
    id: "ia-emprendedores",
    title: "IA para Emprendedores",
    icon: Rocket,
  },
  {
    id: "ia-generativa-contenido",
    title: "IA Generativa para Contenido",
    icon: Sparkles,
  },
  {
    id: "ia-toma-decisiones",
    title: "IA para Toma de Decisiones",
    icon: GitBranch,
  },
  {
    id: "automatizacion-nocode-ia",
    title: "Automatización No-Code con IA",
    icon: Blocks,
  },
  {
    id: "casos-uso-reales-ia",
    title: "Casos de Uso Reales con IA",
    icon: Lightbulb,
  },
];

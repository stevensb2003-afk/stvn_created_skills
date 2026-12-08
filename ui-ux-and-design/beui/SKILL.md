---
name: beui
description: >-
  Motion component library for React and Next.js (beui.dev / starc007/ui-components). Provides animated primitives, agent UI components, interactive charts, and blocks built with React, Tailwind CSS, and Motion (Framer Motion). Use when designing or implementing animated interfaces, AI chat/agent workspaces, or installing components via shadcn CLI or the beUI MCP server.
---

# beUI — Motion Component Library for React & Next.js

> **Source:** [beui.dev](https://beui.dev) | [GitHub: starc007/ui-components](https://github.com/starc007/ui-components)  
> **Philosophy:** Animated components for React and Next.js. Copy the source, own the code. Compatible with the `shadcn/ui` registry.

---

## 1. Prerrequisitos y Configuración en Proyectos

Para que los componentes funcionen en un proyecto React o Next.js, se requieren las siguientes dependencias base:

```bash
npm install motion clsx tailwind-merge
# o con pnpm / bun / yarn
bun add motion clsx tailwind-merge
```

Asegúrate de contar con el helper estándar de Tailwind `cn` en `@/lib/utils`:
```typescript
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
```

---

## 2. Métodos de Instalación de Componentes

### A. Vía CLI de shadcn (Recomendado)
beUI está publicado como registro compatible con `shadcn`:
```bash
# Mediante la URL directa del componente
npx shadcn@latest add https://beui.dev/r/<slug>.json

# O mediante el namespace oficial
npx shadcn@latest add @beui/<slug>
```

### B. Vía MCP Server (`beui`)
El servidor MCP global está configurado en `mcp_config.json` con `https://mcp.beui.dev/mcp`.
Herramientas disponibles en el agente:
* `list_components`: Lista los componentes disponibles con sus categorías.
* `search_components`: Busca componentes por palabra clave (ej. "modal", "chart", "agent").
* `get_component`: Obtiene la definición completa, dependencias y archivos de un componente.
* `get_install_command`: Retorna el comando exacto para instalarlo con `shadcn`.

### C. Endpoints Directos del Registro
* **Índice general:** `https://beui.dev/r`
* **Detalle del componente:** `https://beui.dev/r/{slug}.json`
* **Código fuente plano (Raw):** `https://beui.dev/r/{slug}/raw`
* **Documentación en Markdown:** `https://beui.dev/components/{category}/{slug}.md`

---

## 3. Catálogo de Componentes

### 🤖 Componentes para Interfaces de IA y Agentes (`components/agents/`)
Especialmente diseñados para experiencias conversacionales y flujos agentic:
* **`prompt-input`**: Composer de texto con auto-crecimiento, acciones integradas, selector de modelo y estados de envío/stop animados.
  ```bash
  npx shadcn@latest add https://beui.dev/r/prompt-input.json
  ```
* **`message`** & **`message-bubble`**: Burbujas y filas de chat con alineación independiente, avatares, metadatos y animación de entrada al montar.
* **`message-scroller`**: Viewport con scroll inteligente que sigue el streaming de texto en vivo y libera el control si el usuario scrollea manualmente.
* **`todo-list`**: Lista de tareas colapsable del plan del agente con marcas de estado en morphing y conteo de progreso.
* **`approval-card`**: Tarjeta de decisión para humanos (Human-in-the-Loop) con botones de confirmación, opciones múltiples o inputs personalizados.
* **`tool-approval`**: Tarjeta de permisos para revisar detalles de herramientas antes de autorizar o denegar su ejecución.
* **`tool-result`**: Bloque colapsable para visualización de salidas de terminal y respuestas de APIs con resaltado de sintaxis.
* **`file-diff`**: Visualizador de cambios de código con resaltado sintáctico, numeración de líneas y colapso al completar.
* **`code-block`**: Bloque de código con soporte de streaming estable, botón de copia y líneas enfocadas.
* **`streaming-response`**: Superficie de respuesta con resumen de fuentes expandible y acciones de finalización.
* **`agent-activity`**: Stream adaptativo para mostrar razonamiento (thinking), búsquedas web y llamadas a herramientas.
* **`loading-states`**: Estados de carga con texto shimmereado, progreso y frases de razonamiento cíclicas.
* **`ai-sidebar`**: Barra lateral colapsable para proyectos, carpetas, archivos y marcadores de IA.
* **`chat-app`**: Espacio de trabajo agentic completo que orquesta todos los componentes anteriores en una interfaz integrada.

### ✨ Primitivas de Movimiento e Interacción (`components/motion/`)
* **`button`**: Botones táctiles con físicas de resorte, variantes `StatefulButton`, `MagneticButton` y `MetallicButton`.
* **`morphing-modal`**: Modal estilo Family-app cuyo panel adapta suavemente su altura según la vista interna activa.
* **`center-morph-modal`**: Modal que se despliega desde su centro hacia los bordes y se pliega de la misma forma.
* **`bottom-sheet`**: Panel inferior arrastrable estilo Vaul con snap points, inercia y superficie translúcida.
* **`dock`**: Barra de aplicaciones estilo macOS con efecto de lupa y pastilla activa deslizante.
* **`animated-sidebar`**: Barra lateral navegable que se pliega en un riel de iconos en escritorio o un sheet en móvil.
* **`breadcrumb`**: Migajas de pan con transiciones suaves, separadores personalizables y menú desplegable para rutas largas.
* **`color-selector`**: Selector de colores con anillo deslizante impulsado por físicas de resorte.
* **`tilt-card`**: Tarjeta 3D con inclinación de perspectiva al pasar el cursor y reflejo de brillo dinámico.
* **`bouncy-accordion`**: Acordeón con física elástica ponderada y soporte para usuarios con `prefers-reduced-motion`.
* **`tabs`**: Pestañas tipo pastilla, segmento o subrayado con indicador deslizante mediante `layoutId`.
* **`switch`**: Interruptor de palanca con retroalimentación táctil de resorte.
* **`popover`**: Popover con efecto líquido ("gooey") que se estira al abrirse desde el botón activador.
* **`drawer`**: Panel lateral deslizante con desenfoque de fondo y bloqueo de scroll.
* **`marquee`**: Scroll infinito horizontal o vertical con pausa al hacer hover.
* **`number`**: Contadores numéricos animados (count-up, rolling ticker).
* **`theme-toggle`**: Botón de cambio de tema con animación de revelado circular o persiana usando la API de View Transitions.

### 📊 Gráficos de Datos Animados (`charts/`)
* **`composition-chart`**: Barras apiladas y áreas interactivas con tooltips por periodo.
* **`bump-chart`**: Gráficos de rankings con curvas suaves y puntos interactivos.
* **`funnel-chart`**: Embudos verticales u horizontales con números animados en cada etapa.
* **`heat-calendar`**: Calendario de actividad estilo GitHub con selección de rangos.
* **`liquidity-heatmap`**: Bandas de liquidez animadas a través del precio y el tiempo.
* **`order-book`**: Libro de órdenes con profundidad de compra/venta y balance de volumen.

---

## 4. Buenas Prácticas de Movimiento

1. **Movimiento con propósito:** Usar animaciones para comunicar cambios de estado, foco y jerarquía, no solo como adorno.
2. **Respetar Accesibilidad:** Comprobar siempre `prefers-reduced-motion`. En beUI, los componentes congelan las animaciones o reducen el desplazamiento a una transición suave de opacidad.
3. **Físicas de Resorte (Springs):** Preferir `type: "spring"` con valores como `{ stiffness: 400, damping: 30 }` para botones e interacciones inmediatas, y `{ stiffness: 200, damping: 25 }` para modales y paneles grandes.

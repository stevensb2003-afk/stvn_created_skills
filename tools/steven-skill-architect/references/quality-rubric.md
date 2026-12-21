# Rúbrica de Calidad: "Carnita" vs "Paja" al Diseñar Skills

Usa esta lista como filtro editorial antes de dar por buena cualquier skill.

---

## 1. Test Rápido de "Carnita" (6 Preguntas)
Si respondes "no" a 2 o más, la skill todavía está verde:
1. **¿Tiene decisiones ya resueltas?** *(En lugar de "elige un buen easing", dice "`cubic-bezier(0.16, 1, 0.3, 1)` para entradas rápidas y `back.out(1.4)` solo en badges < 200px").*
2. **¿Nombra trampas reales?** *(Lo que normalmente hace fallar a una IA: un filtro que devuelve 0 resultados, un paquete falso en PyPI, un `z-index` que tapa el texto, una carrera de render).*
3. **¿Tiene un Paso 0 de diagnóstico o verificación?** *(Cómo sabe el agente si el entorno/archivo está listo antes de tocar nada).*
4. **¿Encapsula lo repetitivo en `scripts/`?** *(Si una operación requiere 20 líneas de ffmpeg o parsing JSON repetible, vive en `scripts/`, no pegada mil veces en el prompt).*
5. **¿Define criterio de "Terminado" medible?** *(No "revisa que se vea bien", sino "corre `validate_skill.py`, renderiza frame X y verifica `LUFS` / `exit code 0`").*
6. **¿Respeta el presupuesto de contexto?** *(`SKILL.md` conciso; detalles extensos en `references/`).*

---

## 2. Ingeniería del `description` en el Frontmatter YAML
El agente **solo** ve `name` y `description` al decidir si carga la skill.
- **Incluye:**
  - Qué produce exactamente (el artefacto o resultado).
  - Palabras clave reales que el usuario dice en español e inglés.
  - El comando o nombre (`/mi-skill`, `mi-skill`).
  - Límite negativo cuando haya skills parecidas (*"No usar para X; para eso usa Y"*).
- **Evita:**
  - Descripciones de 1 línea genéricas (*"Helps with video editing"*).
  - Prometer herramientas o pasos que la skill no tiene.

---

## 3. Reglas de Estilo y Seguridad
- **Sin rutas personales:** reemplaza `/Users/nombre/...` por `<SKILL_DIR>`, `$HOME` o variables de entorno.
- **Sin credenciales ni datos privados:** cero tokens, URLs internas privadas o nombres de clientes en ejemplos.
- **Imágenes y assets:** si usas capturas (`ref_01.jpg`, `style-board.jpg`), enlázalas con ruta relativa desde `SKILL.md` (`./assets/ref_01.jpg`) para que funcionen en cualquier máquina donde se copie la carpeta.
- **Código ejecutable completo:** prohíbe `// TODO`, `# ... implement here`, `pass` silenciosos o ejemplos truncados en `scripts/`.

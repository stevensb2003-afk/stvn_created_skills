---
name: steven-launch-compliance-and-trust-audit
description: >-
  Auditoría pre-lanzamiento de 20 controles de exposición legal, privacidad, consentimiento,
  SDKs de terceros, eliminación de dark patterns, veracidad comercial, accesibilidad (alt,
  contraste, teclado), licencias de stock y borrado de datos para aplicaciones web y móviles
  antes de salir a producción. Incluye escáner estático ejecutable (audit_launch_exposure.py).
  Actívalo cuando el usuario escriba "/steven-launch-compliance-and-trust-audit", "/launch-audit",
  "/pre-launch-audit", o pida revisar si su app está expuesta legalmente o lista para lanzar.
  No usar para cabeceras HTTP/SEO técnico (usa steven-seo-seguridad-web) ni para credenciales OAuth
  (usa steven-oauth-verifier).
---

# Pre-Launch Legal, Privacy & Trust Exposure Audit (20 Controles)

Ninguna app debería lanzarse a producción expuesta por los 20 pendientes clásicos de medianoche (*Privacy Policy, ToS, Refund, Cookies, SDKs ocultos, Dark Patterns, Reseñas falsas, Accesibilidad y Borrado de Datos*). Esta skill ejecuta primero un **escaneo estático real del código** y luego entrega un reporte de auditoría accionable con severidades `BLOCKER / WARN / INFO`.

> [!NOTE]
> Este skill es un **checklist técnico-operativo de ingeniería y cumplimiento de producto**, no asesoría legal formal. El agente redacta borradores, localiza brechas en código y prepara los PRs; la validación legal final corresponde siempre al dueño del producto o asesor legal.

---

## Paso 0 — Escaneo Automático del Repositorio (Obligatorio Antes de Opinar)

Ejecuta el auditor incluido sobre el proyecto objetivo (Python 3 stdlib, sin dependencias):

```bash
python3 "<SKILL_DIR>/scripts/audit_launch_exposure.py" "<RUTA_AL_PROYECTO>"
```

Opciones útiles:
- `--format json` → salida estructurada para CI o seguimiento automatizado.
- `--out reports/launch_exposure_audit.md` → guarda el reporte Markdown en el proyecto.

**Regla de Evidencia:** Nunca marques un control como `[PASS]` sin haber verificado el archivo, ruta, componente o salida del escáner en el repositorio real.

---

## Tabla de Severidad

| Severidad | Significado | Regla de Release |
| :---: | :--- | :--- |
| **`BLOCKER`** | Exposición directa de privacidad, legal, cobro engañoso, accesibilidad rota o datos sin consentimiento. | **Detiene el lanzamiento** hasta corregir o recibir aceptación explícita de riesgo del propietario. |
| **`WARN`** | Brecha relevante que aumenta fricción, rechazo en App Store/Play Store o riesgo reputacional. | Corregir antes de campañas de tráfico pago o publicación en tiendas. |
| **`INFO`** | Mejora recomendada o elemento que requiere confirmación humana fuera del código (ej. facturas de stock). | Documentar en el checklist de salida. |

---

## Los 20 Controles de Exposición Pre-Lanzamiento

Guía completa de remediación, plantillas de rutas, banners opt-in, encabezados `List-Unsubscribe` y endpoints de borrado en **[`./references/20-point-launch-exposure-matrix.md`](./references/20-point-launch-exposure-matrix.md)**.

### Pilar 1 — Páginas Legales e Identidad del Negocio (Controles 1–4, 16)
1. **`[BLOCKER]` Privacy Policy:** Ruta pública accesible (`/privacy` o `/privacidad`) enlazada en footer, registro y tiendas, detallando qué datos se recolectan, base legal, procesadores y contacto.
2. **`[BLOCKER]` Terms of Service:** Ruta `/terms` o `/terminos` especificando uso permitido, límites de responsabilidad, jurisdicción y renovación de suscripciones.
3. **`[WARN]` Refund Policy:** Condiciones claras de reembolso/cancelación visibles antes del checkout (obligatorio para reducir contracargos en Stripe/Paddle/tiendas).
4. **`[WARN]` Cookie Policy:** Inventario transparente de cookies esenciales vs analíticas/marketing (`/cookies`).
5. **`[WARN]` Business Details (Control #16):** Nombre legal o comercial real, correo de soporte verificado, país/dirección comercial en footer/contacto.

### Pilar 2 — Privacidad, Consentimiento y Gobernanza de Datos (Controles 5–8, 17–18, 20)
6. **`[BLOCKER]` Cookie Consent Banner (Control #5):** Bloquea scripts no esenciales (Meta Pixel, GA4 marketing, TikTok) hasta obtener consentimiento explícito; ofrece aceptar y rechazar con igual jerarquía visual.
7. **`[BLOCKER]` Form Consents (Control #6):** Casillas de marketing/comunicaciones **desmarcadas por defecto** (`defaultChecked={false}`) y texto claro junto a cada formulario de captura.
8. **`[WARN]` Collect Only Needed Data (Control #7):** Audita formularios y esquemas DB para eliminar campos innecesarios (teléfono, dirección, fecha de nacimiento si no son requeridos por el servicio).
9. **`[BLOCKER]` Audit Third-Party SDKs (Control #8):** Inventaría cada SDK en `package.json`, `index.html`, `Podfile` o `build.gradle` (analytics, crashlytics, ads, chat widgets) y verifica que todos estén declarados en la Privacy Policy.
10. **`[BLOCKER]` Age Consent for Kids' Data (Control #17):** Si la app puede ser usada por menores (`< 13 / < 16` según COPPA/GDPR), exige verificación de edad y consentimiento parental o declara restricción explícita de edad.
11. **`[BLOCKER]` Unsubscribe Link in Emails (Control #18):** Todo correo promocional o de digest incluye enlace funcional de baja en 1 clic + cabeceras `List-Unsubscribe` y `List-Unsubscribe-Post`.
12. **`[BLOCKER]` Data Deletion Request Option (Control #20):** Botón funcional `"Eliminar mi cuenta y datos"` (requisito obligatorio de Apple App Store, Google Play, Meta y GDPR/Ley 8968) o flujo documentado verificable.

### Pilar 3 — Veracidad Comercial y Cero Dark Patterns (Controles 9–12)
13. **`[BLOCKER]` Remove Dark Patterns (Control #9):** Cero contadores falsos, cero casillas premarcadas, cero cancelación escondida (*roach motel*), cero *confirmshaming*.
14. **`[BLOCKER]` No Hidden Fees (Control #10):** Impuestos, envíos, recurrencia anual y fecha de primer cobro tras trial visibles antes de confirmar pago.
15. **`[BLOCKER]` No Fake Reviews (Control #11):** Cero testimonios inventados por IA, avatares stock con nombres falsos o calificaciones `4.9★` sin respaldo real.
16. **`[WARN]` No Unsupported Claims (Control #12):** Cero promesas sin evidencia (`"10× más ventas garantizado"`, `"#1 mundial"`, `"100% libre de errores"`, `"Loved by 50,000 teams"` sin fuente).

### Pilar 4 — Accesibilidad Base y Licencias de Activos (Controles 13–15, 19)
17. **`[WARN]` Add `alt` Text (Control #13):** Toda imagen informativa declara `alt` descriptivo (`alt=""` + `aria-hidden="true"` solo si es puramente decorativa).
18. **`[BLOCKER]` Fix Color Contrast (Control #14):** Texto normal `>= 4.5:1`, texto grande/componentes UI `>= 3:1` (WCAG 2.1 AA) en light y dark mode.
19. **`[BLOCKER]` Keyboard Navigation (Control #15):** Todos los flujos críticos (menú, modales, formularios, checkout) operables con `Tab / Shift+Tab / Enter / Escape` y `:focus-visible` visible (nunca `outline: none` sin reemplazo).
20. **`[WARN]` License Any Stock Images / Media (Control #19):** Ninguna imagen/fuente/audio descargada sin licencia verificada (CC0, licencia comercial pagada o activo propio documentado en `ASSETS_LICENSE.md`).

---

## Formato Obligatorio del Reporte Final

Entrega al usuario un bloque estructurado con:
1. **Veredicto:** `READY` (`0 BLOCKER`), `NEEDS FIXES` (`>= 1 BLOCKER`), con conteo exacto `PASS / BLOCKER / WARN / INFO`.
2. **Evidencia del escáner:** salida real de `audit_launch_exposure.py`.
3. **Tabla de brechas priorizada** (Control `#`, Severidad, Archivo/Línea exacto, Corrección propuesta).
4. **Acciones automatizables vs. decisiones humanas:** qué puede implementar el agente ya (rutas legales borrador, `alt`, `:focus-visible`, endpoints de baja/borrado) y qué requiere aprobación/datos del titular (razón social, política de reembolso real, licencias de fotos).

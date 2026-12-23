# Matriz de Remediación de los 20 Controles Pre-Lanzamiento

Guía práctica de implementación para `steven-launch-compliance-and-trust-audit`.

---

## 1. Rutas Legales e Identidad (`#1, #2, #3, #4, #16`)

Crea rutas dedicadas y enlázalas de forma persistente en el `<footer>` global, pantallas de registro y pantallas de checkout/paywall:
- `/privacy` — Qué datos se recogen, para qué se usan, subprocesadores (Firebase/GCP, Stripe, Resend, analytics), retención, derechos de acceso/borrado y correo de privacidad.
- `/terms` — Reglas de uso, propiedad intelectual, facturación/renovación automática, limitación de responsabilidad y ley aplicable.
- `/refunds` (o sección dedicada en `/terms`) — Ventana exacta de reembolso (ej. `14 días` o política prorrateada) y correo de soporte.
- `/cookies` — Tabla con nombre de cookie, tipo (`Essential`, `Analytics`, `Marketing`), proveedor y expiración.
- **Identidad en Footer:** Razón social / nombre comercial, país/ciudad y correo real de soporte (`support@tudominio.com`).

---

## 2. Consentimiento de Cookies y Formularios (`#5, #6, #7, #8, #17`)

### Regla de Bloqueo de Trackers Hasta Consentimiento (`#5`)
No cargues scripts de publicidad o analítica no esencial (`gtag`, `fbq`, `ttq`, `hotjar`) en `<head>` antes de que el usuario acepte:
```ts
export type ConsentState = { analytics: boolean; marketing: boolean };

export function shouldLoadAnalytics(consent: ConsentState | null): boolean {
  return Boolean(consent?.analytics);
}
```
El banner debe ofrecer **"Rechazar no esenciales"** y **"Aceptar"** con igual visibilidad y sin botones escondidos.

### Formularios Sin Pre-Marcado (`#6`)
```tsx
<label className="flex items-start gap-2.5 text-sm">
  <input type="checkbox" name="marketingOptIn" defaultChecked={false} className="mt-1" />
  <span>Acepto recibir novedades por correo (puedes darte de baja en 1 clic).</span>
</label>
```

### Auditoría de SDKs de Terceros (`#8`)
Lista todos los paquetes/scripts activos en `package.json`, `index.html`, `app/layout.tsx`, `Info.plist` o `AndroidManifest.xml` (Stripe, Firebase Analytics, PostHog, Sentry, Intercom, Meta Pixel, Google Tag Manager, Mixpanel, Amplitude, Segment, Clarity) y confirma que cada uno figure en `/privacy` y en los formularios *App Privacy / Data Safety* de Apple y Google.

### Verificación de Edad / Menores (`#17`)
- Si el producto es para adultos/B2B: incluye declaración explícita en `/terms` y `/privacy` (*"Servicio dirigido a mayores de 18 años; no recopilamos datos de menores conscientemente"*).
- Si permite menores (`< 13` en EE. UU. COPPA / `< 16` en UE GDPR): implementa *age gate* neutro antes de recolectar datos personales y flujo de consentimiento parental verificable.

---

## 3. Veracidad, Cero Dark Patterns y Facturación Limpia (`#9, #10, #11, #12`)

- **Reemplaza claims sin respaldo:**
  - Mal: `"#1 AI platform · Loved by 50,000+ teams · 10x faster guaranteed"` (cuando no es verificable).
  - Bien: `"Reduce la revisión manual de facturas con validación XSD automática antes de enviar."`
- **Reseñas:** Solo muestra testimonios con permiso real y verificables; elimina placeholder reviews antes del lanzamiento.
- **Checkout transparente:** Muestra subtotal, impuestos/IVA, total exacto, frecuencia de cobro y fecha exacta de fin de prueba antes del botón final.

---

## 4. Accesibilidad Base (`#13, #14, #15`)

- **Imágenes (`#13`):**
  - Informativa: `<img src="/dashboard.png" alt="Panel mensual de flujo de caja por obra" />`
  - Decorativa: `<img src="/pattern.svg" alt="" aria-hidden="true" />`
- **Contraste (`#14`):** Ejecuta auditoría automatizada (Lighthouse / Chrome DevTools A11y) asegurando `>= 4.5:1` en texto normal y `>= 3:1` en texto grande e íconos interactivos.
- **Teclado (`#15`):** Navega el sitio entero solo con `Tab`, `Shift+Tab`, `Enter`, `Space` y `Escape`:
  - Todo modal atrapa foco (*focus trap*) y cierra con `Escape`.
  - Todo elemento interactivo tiene `:focus-visible` nítido.
  - Ningún `<div>` clicable sin `role="button"` ni manejador de teclado (preferir siempre `<button>` y `<a href>`).

---

## 5. Emails, Licencias de Stock y Borrado de Datos (`#18, #19, #20`)

### Cabeceras Obligatorias en Correos Transaccionales/Marketing (`#18`)
```http
List-Unsubscribe: <https://tudominio.com/api/unsubscribe?token=SIGNED_TOKEN>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```
Y enlace visible `"Cancelar suscripción"` en el pie de todo correo no estrictamente transaccional.

### Registro de Licencias de Activos (`#19`)
Mantén un archivo `ASSETS_LICENSE.md` en la raíz del proyecto listando fuente y licencia (`CC0`, `Unsplash/Pexels`, `Adobe Stock`, `Propio`) de cada foto, ícono, fuente y audio usado.

### Borrado de Cuenta y Datos (`#20`)
- En la app autenticada: **Configuración → Cuenta → Eliminar cuenta y todos mis datos** (protegido con re-autenticación o confirmación explícita) que elimine/anonimice PII en DB, Storage y Auth (conservando únicamente lo exigido por ley tributaria si aplica, explicado en `/privacy`).
- Además, habilita una URL pública `/delete-account` (requerida por Google Play Console) explicando cómo solicitar el borrado.

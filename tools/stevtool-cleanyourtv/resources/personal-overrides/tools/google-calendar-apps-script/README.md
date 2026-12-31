# Google Calendar para CleanYourTV (`classic` y `minimal`)

Ambas ediciones de CleanYourTV comparten el mismo motor de Google Calendar (`CalendarStore` + `CalendarParser`) y aceptan **cualquiera de estos dos orígenes** automáticamente:

## Opción 1 (Recomendada): Google Apps Script JSON (`Code.gs`)
- Payload diminuto (~3 KB), recurrencias (`RRULE`) exactas, múltiples calendarios con sus colores reales y cero OAuth en el TV.
1. Abre [script.google.com](https://script.google.com) → **Nuevo proyecto**.
2. Pega el contenido de [`Code.gs`](./Code.gs) y define `SECRET_TOKEN`.
3. **Implementar → Nueva implementación → Aplicación web** (`Ejecutar como: Yo`, `Acceso: Cualquier persona`).
4. Usa la URL resultante con `?token=TU_CLAVE`.

## Opción 2 (Cero configuración externa): Dirección secreta iCal (`.ics`)
1. Abre [calendar.google.com](https://calendar.google.com) en una computadora.
2. **Configuración → Configuración de mis calendarios → [tu calendario] → Integrar calendario**.
3. Copia la **Dirección secreta en formato iCal** (`.ics`).

## Cómo vincularla en tu televisor (sin teclear en el control remoto)
1. **Por QR en red local:** abre **Ajustes del lanzador → Google Calendar → Vincular (QR LAN)** y escanea desde tu celular conectado al mismo Wi-Fi.
2. **O por ADB (`config.json`):** agrega `"calendar_url": "https://..."` en el `config.json` del tema del TV.

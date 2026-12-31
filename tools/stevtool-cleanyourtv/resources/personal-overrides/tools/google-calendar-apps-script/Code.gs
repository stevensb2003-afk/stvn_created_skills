/**
 * CleanYourTV — Google Calendar JSON Endpoint (Google Apps Script)
 *
 * Ventajas frente a .ics crudo u OAuth en Android TV:
 *  - Expande recurrencias (RRULE) de forma 100% exacta usando Google.
 *  - Reúne múltiples calendarios con sus colores reales de Google Calendar.
 *  - Payload minúsculo (~2-4 KB) ideal para Android TVs con 1-2 GB RAM.
 *  - Cero OAuth ni Google Cloud Console en el televisor.
 *
 * Despliegue (2 minutos):
 *  1. Abre https://script.google.com y crea un proyecto nuevo ("CleanYourTV Calendar").
 *  2. Pega este archivo en Code.gs y cambia SECRET_TOKEN por una clave propia.
 *  3. Clic en Implementar > Nueva implementación > Aplicación web:
 *       - Ejecutar como: Yo
 *       - Quién tiene acceso: Cualquier persona
 *  4. Copia la URL generada y agrégale ?token=TU_CLAVE_SECRETA
 *     Ejemplo: https://script.google.com/macros/s/AKfycb.../exec?token=MI_CLAVE_123
 *  5. Vincúlala en tu TV usando el QR desde Ajustes del lanzador > Google Calendar
 *     o poniéndola en config.json como "calendar_url".
 */

const SECRET_TOKEN = "CAMBIA_ESTA_CLAVE_SECRETA";
const DAYS_BACK = 2;
const DAYS_AHEAD = 14;
// Opcional: deja vacío [] para leer todos tus calendarios visibles, o lista nombres exactos.
const ONLY_CALENDARS = [];

function doGet(e) {
  const token = (e && e.parameter && e.parameter.token) ? String(e.parameter.token) : "";
  if (SECRET_TOKEN && SECRET_TOKEN !== "CAMBIA_ESTA_CLAVE_SECRETA" && token !== SECRET_TOKEN) {
    return ContentService.createTextOutput(JSON.stringify({ error: "unauthorized" }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  const now = new Date();
  const start = new Date(now.getTime() - DAYS_BACK * 24 * 60 * 60 * 1000);
  const end = new Date(now.getTime() + DAYS_AHEAD * 24 * 60 * 60 * 1000);

  const calendars = CalendarApp.getAllCalendars();
  const events = [];

  for (let i = 0; i < calendars.length; i++) {
    const cal = calendars[i];
    if (cal.isHidden()) continue;
    const calName = cal.getName();
    if (ONLY_CALENDARS.length > 0 && ONLY_CALENDARS.indexOf(calName) === -1) continue;

    const color = cal.getColor() || "#78A9FF";
    const list = cal.getEvents(start, end);
    for (let j = 0; j < list.length; j++) {
      const ev = list[j];
      events.push({
        title: ev.getTitle() || "",
        start: ev.getStartTime().toISOString(),
        end: ev.getEndTime().toISOString(),
        allDay: ev.isAllDayEvent(),
        location: ev.getLocation() || "",
        calendar: calName,
        color: color
      });
    }
  }

  events.sort(function (a, b) {
    return new Date(a.start).getTime() - new Date(b.start).getTime();
  });

  return ContentService.createTextOutput(JSON.stringify({
    generatedAt: now.toISOString(),
    events: events
  })).setMimeType(ContentService.MimeType.JSON);
}

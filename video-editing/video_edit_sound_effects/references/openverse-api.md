# Guía Técnica: Openverse Audio API (+5.25M de Sonidos sin Registro — Prioridad #1)

> **Regla Openverse-First:** Openverse es SIEMPRE la primera fuente obligatoria antes de conformarse con packs locales genéricos, `uisfx` o síntesis con `earshot make`. Para cada escena específica del video, descarga **3 a 6 candidatos reales** de Openverse, audítalos con `earshot rank` / `earshot find` / `earshot realness` para elegir el que mejor encaja, y re-indexa con `Real SFX` (`build_index.py`).

**Openverse** (mantenido por WordPress.org) es un buscador abierto de medios con licencia Creative Commons y dominio público. Su catálogo de audio indexa más de **5.25 millones de archivos** verificados en vivo:

| Proveedor (`source`) | Cantidad aproximada | Mejor uso en video |
|---|---:|---|
| `freesound` | ~591,899 | **Principal para SFX** (whooshes, clics, teclados, impactos, puertas, foley, ambientes). |
| `wikimedia_audio` | ~4,020,991 | Grabaciones históricas, naturaleza, instrumentos, pronunciaciones (ojo: gran parte es voz hablada). |
| `jamendo` | ~644,711 | Música de fondo / pistas musicales (filtrar licencias comerciales con cuidado). |

---

## 1. Endpoints Oficiales (Sin Registro ni API Key)

| Acción | Endpoint |
|---|---|
| Buscar audio | `GET https://api.openverse.org/v1/audio/` |
| Detalle de un audio | `GET https://api.openverse.org/v1/audio/{id}/` |
| Audios relacionados | `GET https://api.openverse.org/v1/audio/{id}/related/` |
| Picos de forma de onda | `GET https://api.openverse.org/v1/audio/{id}/waveform/` |
| Estadísticas por proveedor | `GET https://api.openverse.org/v1/audio/stats/` |

**Requisito de buena práctica HTTP:** Envía siempre un header `User-Agent` descriptivo (ej. `AntigravityVideoSFX/1.0`) y respeta los rate limits.

---

## 2. Parámetros Verificados en Producción

| Parámetro | Valores válidos | Recomendación para SFX |
|---|---|---|
| `q` | Texto libre en inglés | Usa sustantivo físico + acción: `deep whoosh`, `mechanical keyboard`, `wooden door slam`, `water drop`. |
| `source` | `freesound`, `wikimedia_audio`, `jamendo` | **Usa `source=freesound`** para efectos de sonido y foley. |
| `license` | `cc0`, `pdm`, `by`, `by-sa`, `by-nc`, `by-nd`, `by-nc-sa`, `by-nc-nd` | **Por defecto usa `license=cc0`** (o `license=cc0,pdm` para cero atribución obligatoria; `cc0,by` si puedes incluir `CREDITS.md`). |
| `license_type` | `commercial`, `modification`, `all`, `all-cc` | Útil si buscas `license_type=commercial,modification` (incluye CC0 y CC-BY). |
| `length` | `shortest`, `short`, `medium`, `long` | Usa `length=shortest` para one-shots y `short`/`medium` para ambientes; **siempre post-filtra por `duration` (ms)**. |
| `category` | `sound_effect`, `music`, `audiobook`, `podcast`, `news`, `pronunciation` | **CUIDADO (ver Trampa #1 abajo):** NO la uses junto con `source=freesound`. |
| `page` / `page_size` | Enteros (`page_size` hasta 20 anónimo / 50 con token) | Para uso anónimo mantén `page_size=20` y `page=1..12` (top ~240 resultados). |
| `format` | `json` | Recomendado para forzar respuesta JSON en clientes simples. |

---

## 3. Trampas Críticas Verificadas (Evita Errores Comunes)

### Trampa #1: `category=sound_effect` devuelve 0 resultados en Freesound
Aunque la API documenta `category=sound_effect`, los registros indexados desde Freesound casi siempre llegan con `"category": null`.
- **Incorrecto:** `?q=whoosh&source=freesound&category=sound_effect` → devuelve `result_count: 0`.
- **Correcto:** `?q=whoosh&source=freesound&license=cc0&length=shortest` → devuelve cientos de whooshes reales.

### Trampa #2: `url` vs `alt_files` (Descarga sin login vs WAV con cuenta Freesound)
Cada elemento devuelto en `results[]` trae dos tipos de URL:
- `result["url"]`: Por ejemplo `https://cdn.freesound.org/previews/351/351256_2247456-hq.mp3`. **Se descarga directamente por HTTPS sin registro ni API key** en calidad HQ MP3/OGG (ideal para la gran mayoría de videos web/redes).
- `result["alt_files"][*]["url"]`: En Freesound suele apuntar a `https://freesound.org/apiv2/sounds/351256/download/`, lo cual **requiere cuenta / OAuth de Freesound** para descargar el WAV original sin compresión. Úsalo solo si necesitas un master de cine y el usuario te da su descarga manual o token de Freesound.

### Trampa #3: Duración en milisegundos y falsos positivos
- El campo `duration` viene en **milisegundos** (`3155` = `3.155 s`). Puede ser `null` en algunos registros.
- Muchos archivos en Freesound contienen **varias tomas seguidas** (ej. 10 clics de mouse en 15 segundos) o silencio al inicio. Por eso **siempre pasa los candidatos por `earshot find` / `earshot describe`** antes de colocarlos o usa el recorte por onsets de `Real SFX`.

### Trampa #4: Rate Limits Anónimos
Sin registro, Openverse limita aproximadamente a **~20 peticiones/minuto** y **~200 peticiones/día** por IP (y limita la paginación profunda).
- Si recibes HTTP `429 Too Many Requests`, espera y reintenta respetando `Retry-After`.
- Si necesitas hacer descargas masivas constantes, puedes registrar una app gratuita en `https://api.openverse.org/v1/auth_tokens/register/` (OAuth2 `client_credentials`) y pasar `OPENVERSE_ACCESS_TOKEN` en el header `Authorization: Bearer <token>`.

### Trampa #5: Consultas de muchas palabras devuelven 0 resultados
Openverse exige coincidencia tipo **AND** entre las palabras de `q`. Si buscas `"soft room tone wind ambience"` probablemente devolverá `0` resultados.
- **Correcto:** usa **1 a 2 palabras clave limpias en inglés** (`impact`, `riser`, `whoosh`, `paper`, `ambience`, `door slam`) y deja que `earshot rank` filtre el timbre exacto entre los candidatos descargados.

---

## 4. Estructura Real de un Resultado JSON de Openverse

```json
{
  "id": "eab8a6e2-0ac8-4615-9e0d-ebde30523783",
  "title": "Deep Whoosh #1",
  "foreign_landing_url": "https://freesound.org/people/Kinoton/sounds/351256",
  "url": "https://cdn.freesound.org/previews/351/351256_2247456-hq.mp3",
  "creator": "Kinoton",
  "creator_url": "https://freesound.org/people/Kinoton",
  "license": "cc0",
  "license_version": "1.0",
  "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
  "source": "freesound",
  "filesize": 69196,
  "filetype": "mp3",
  "duration": 3155,
  "bit_rate": 128000,
  "tags": [{ "name": "whoosh" }, { "name": "transition" }, { "name": "sfx" }],
  "attribution": "\"Deep Whoosh #1\" by Kinoton is marked with CC0 1.0. To view the terms, visit https://creativecommons.org/publicdomain/zero/1.0/."
}
```

---

## 5. Ejemplos Rápidos con `curl` y con `openverse_fetch.py`

### Consulta directa con `curl`
```bash
curl -sG "https://api.openverse.org/v1/audio/" \
  -H "User-Agent: AntigravityVideoSFX/1.0" \
  --data-urlencode "q=whoosh" \
  --data-urlencode "source=freesound" \
  --data-urlencode "license=cc0" \
  --data-urlencode "length=shortest" \
  --data-urlencode "page_size=5" | python3 -m json.tool
```

### Descarga automática compatible con Real SFX (`scripts/openverse_fetch.py`)
```bash
# Construir pack inicial (8 roles: whoosh, impact, riser, pop, click, typing, foley, ambience)
python3 "<SKILL_DIR>/scripts/openverse_fetch.py" \
  --pack-starter --out ~/Sounds/openverse-sfx

# Buscar y descargar una categoría puntual (ej. golpes de puerta CC0 <= 3 s)
python3 "<SKILL_DIR>/scripts/openverse_fetch.py" \
  --query "wooden door slam" --role impact --max-sec 3.0 --limit 6 --out ~/Sounds/openverse-sfx

# Descargar un bed de ambiente largo (10 a 60 segundos)
python3 "<SKILL_DIR>/scripts/openverse_fetch.py" \
  --query "soft room tone wind ambience" --role ambience --length short --min-sec 10 --max-sec 60 --limit 4 --out ~/Sounds/openverse-sfx
```

El script guarda:
- Los archivos ordenados por subcarpeta de rol (`<out>/<role>/<slug>_<id8>.<ext>`).
- `catalog.csv` con las columnas nativas que lee `Real SFX` (`file,type,source,hit,hits_in_source,src_start_s`).
- `openverse_manifest.json` con metadatos completos.
- `CREDITS.md` listo para pegar en YouTube, Instagram, TikTok o documentación del cliente.

---

## 6. Reglas de Licencias y Cumplimiento

| Licencia | Uso comercial | Requiere atribución | Permitido por defecto |
|---|---|---|---|
| `cc0` / `pdm` | Sí | No (recomendado guardar `CREDITS.md` igual como respaldo ante reclamos de plataformas) | **Sí (preferida)** |
| `by` (CC-BY) | Sí | **Sí, obligatoria** (copiar `attribution` de `CREDITS.md`) | Sí, con créditos |
| `by-sa` | Sí | Sí + obliga a licenciar derivados bajo ShareAlike | Evitar salvo proyectos CC-BY-SA |
| `by-nc`, `by-nd`, `by-nc-sa`, `by-nc-nd` | **No** (o sin derivados) | Sí | **NO usar en videos comerciales/clientes** |

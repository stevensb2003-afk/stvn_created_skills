# `steven-launch-compliance-and-trust-audit`

Auditoría pre-lanzamiento de **20 controles de exposición** (legal, privacidad, consentimiento, SDKs de terceros, cero dark patterns, accesibilidad base, licencias de stock y borrado de datos) con escáner estático ejecutable en Python 3 stdlib.

## Requisitos
- Python 3.9+ (solo librería estándar, cero instalaciones externas).

## Uso del Escáner
```bash
python3 scripts/audit_launch_exposure.py /ruta/a/tu-proyecto
python3 scripts/audit_launch_exposure.py /ruta/a/tu-proyecto --format json
python3 scripts/audit_launch_exposure.py /ruta/a/tu-proyecto --out launch_audit.md
```

## Activación
```text
/steven-launch-compliance-and-trust-audit
```

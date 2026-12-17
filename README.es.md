![ARA 1230 demo](assets/demo.gif)

# ARA 1230 · Gestor de Calidad de Fábrica

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="84" alt="ARA 1230 logo">

> Organiza procesos e indicadores de calidad de fábrica en un panel local.

Parte de la familia ARA 12xx — Trabajo, Negocios y Producción. Local y privado por diseño. Paleta/diseño: dorado viejo sobre marrón-negro, héroe sello de inspección.

## Qué hace

Convierte conteos de inspección por proceso en indicadores de calidad: ppm frente a la meta, rendimiento a la primera, retrabajo, acciones correctivas vencidas, nota 0–100 y estado verde/ámbar/rojo, con próximas acciones sugeridas y resumen de planta (ppm general, peor proceso).

## Características

- ppm vs meta con estado verde/ámbar/rojo por proceso
- Rendimiento a la primera y retrabajo
- Acciones correctivas vencidas destacadas con próximas acciones
- Interfaz web trilingüe (EN/PT/ES) con preferencia de idioma guardada
- Local/private server on `127.0.0.1:12300`, Python 3.12 (standard library only)
- CLI: `demo`, `analyze`, `grafico`, `serve`, `--version` (accepts `--lang en|pt|es`)
- Deterministic offline demo with fictional data (reference date 2026-12-17)

## Demo sin conexión (determinista, datos ficticios)

```bash
./bin/ara1230 demo
./bin/ara1230 analyze exemplo/processos.json
```

```json
{
  "agent": "ara1230",
  "referenceDate": "2026-12-17",
  "processes": [
    {
      "name": "Cutting",
      "inspected": 12000,
      "defects": 36,
      "ppm": 3000.0,
      "targetPpm": 3000.0,
      "firstPassYieldPct": 99.7,
      "reworkPct": 0.2,
      "overdueActions": 0,
      "status": "green",
      "score": 99.6,
      "actions": []
    },
    {
      "name": "Welding",
      "inspected": 9800,
      "defects": 88,
      "ppm": 8979.6,
      "targetPpm": 3000.0,
      "firstPassYieldPct": 99.102,
      "reworkPct": 0.622,
      "overdueActions": 2,
      "status": "red",
      "score": 38.9,
      "actions": [
        "Open corrective action: ppm above target",
        "Clear 2 overdue corrective action(s)"
      ]
    },
    {
      "name": "Painting",
      "inspected": 8600,
      "defects": 54,
      "ppm": 6279.1,
      "targetPpm": 2500.0,
      "firstPassYieldPct": 99.372,
      "reworkPct": 0.465,
      "overdueActions": 1,
      "status": "red",
      "score": 56.3,
      "actions": [
        "Open corrective action: ppm above target",
        "Clear 1 overdue corrective action(s)",
        "High rework share: review process capability"
      ]
    },
    {
      "name": "Assembly",
      "inspected": 15000,
      "defects": 30,
      "ppm": 2000.0,
      "targetPpm": 2000.0,
      "firstPassYieldPct": 99.8,
      "reworkPct": 0.12,
      "overdueActions": 0,
      "status": "green",
      "score": 99.8,
      "actions": []
    }
  ],
  "summary": {
    "inspected": 45400,
    "defects": 208,
    "overallPpm": 4581.5,
    "firstPassYieldPct": 99.542,
    "processesAtRisk": 2,
    "overdueActions": 3,
    "worstProcess": "Welding"
  },
  "metrics": [
    4581.5,
    99.542,
    2,
    3
  ]
}
```

## Captura de la interfaz

![ARA 1230 interface](assets/print.png)

## Gráfico generado

![ARA 1230 chart](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1230 serve        # http://127.0.0.1:12300  (EN default; PT/ES selector, saved preference)
./bin/ara1230 --version
make check                # tests + deterministic chart diff + demo + example
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1230","porta":12300}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON body like `exemplo/processos.json`, returns the analysis with `metrics`

## Pruebas

```bash
make test
```

Tests cover the core calculations, the trilingual UI (EN/PT/ES key parity, selector, localStorage, English default), the three READMEs, the HTTP endpoints and the deterministic chart.

## Privacidad

Se ejecuta solo en `127.0.0.1:12300`. Sin nube, sin telemetría, sin peticiones externas, cero dependencias: los datos de tu fábrica nunca salen de esta máquina.

## Límites honestos

Indicadores calculados desde los conteos que aportes. Apoya — y no sustituye — tu sistema de gestión de calidad, la inspección calibrada, auditorías internas/externas ni la certificación ISO. Los planes de muestreo y criterios de aceptación siguen siendo tu responsabilidad.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

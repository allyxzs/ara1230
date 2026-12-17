![ARA 1230 demo](assets/demo.gif)

# ARA 1230 · Factory Quality Manager

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="84" alt="ARA 1230 logo">

> Organize factory quality processes and indicators in one local panel.

Part of the ARA 12xx family — Work, Business & Production. Local and private by design. Palette/layout: old gold on dark brown-black, inspection-stamp hero.

## What it does

Turns per-process inspection counts into quality indicators: ppm versus target, first-pass yield, rework share, overdue corrective actions, a 0–100 score and green/amber/red status, with suggested next actions and a plant summary (overall ppm, worst process).

## Features

- ppm vs target with green/amber/red status per process
- First-pass yield and rework indicators
- Overdue corrective actions surfaced with next actions
- Trilingual web UI (EN/PT/ES) with saved language preference
- Local/private server on `127.0.0.1:12300`, Python 3.12 (standard library only)
- CLI: `demo`, `analyze`, `grafico`, `serve`, `--version` (accepts `--lang en|pt|es`)
- Deterministic offline demo with fictional data (reference date 2026-12-17)

## Offline demo (deterministic, fictional data)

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

## Screenshot

![ARA 1230 interface](assets/print.png)

## Generated chart

![ARA 1230 chart](assets/grafico.svg)

## Run it

```bash
./bin/ara1230 serve        # http://127.0.0.1:12300  (EN default; PT/ES selector, saved preference)
./bin/ara1230 --version
make check                # tests + deterministic chart diff + demo + example
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1230","porta":12300}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON body like `exemplo/processos.json`, returns the analysis with `metrics`

## Tests

```bash
make test
```

Tests cover the core calculations, the trilingual UI (EN/PT/ES key parity, selector, localStorage, English default), the three READMEs, the HTTP endpoints and the deterministic chart.

## Privacy

Runs only on `127.0.0.1:12300`. No cloud, no telemetry, no external requests, zero dependencies — your factory data never leaves this machine.

## Honest limits

Indicators computed from the counts you provide. This supports — and does not replace — your quality management system, calibrated inspection, internal/external audits or ISO certification. Sampling plans and acceptance criteria remain your responsibility.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

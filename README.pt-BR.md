![ARA 1230 demo](assets/demo.gif)

# ARA 1230 · Gestor de Qualidade de Fábrica

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="84" alt="ARA 1230 logo">

> Organize processos e indicadores de qualidade de fábrica num painel local.

Parte da família ARA 12xx — Trabalho, Negócios & Produção. Local e privado por desenho. Paleta/layout: dourado velho sobre marrom-preto, herói carimbo de inspeção.

## O que faz

Transforma contagens de inspeção por processo em indicadores de qualidade: ppm versus meta, rendimento de primeira passagem, retrabalho, ações corretivas atrasadas, nota 0–100 e status verde/âmbar/vermelho, com próximas ações sugeridas e resumo da planta (ppm geral, pior processo).

## Recursos

- ppm vs meta com status verde/âmbar/vermelho por processo
- Rendimento de primeira passagem e retrabalho
- Ações corretivas atrasadas em destaque com próximas ações
- Interface web trilíngue (EN/PT/ES) com preferência de idioma salva
- Local/private server on `127.0.0.1:12300`, Python 3.12 (standard library only)
- CLI: `demo`, `analyze`, `grafico`, `serve`, `--version` (accepts `--lang en|pt|es`)
- Deterministic offline demo with fictional data (reference date 2026-12-17)

## Demo offline (determinística, dados fictícios)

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

## Print da interface

![ARA 1230 interface](assets/print.png)

## Gráfico gerado

![ARA 1230 chart](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1230 serve        # http://127.0.0.1:12300  (EN default; PT/ES selector, saved preference)
./bin/ara1230 --version
make check                # tests + deterministic chart diff + demo + example
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1230","porta":12300}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON body like `exemplo/processos.json`, returns the analysis with `metrics`

## Testes

```bash
make test
```

Tests cover the core calculations, the trilingual UI (EN/PT/ES key parity, selector, localStorage, English default), the three READMEs, the HTTP endpoints and the deterministic chart.

## Privacidade

Roda só em `127.0.0.1:12300`. Sem nuvem, sem telemetria, sem requisições externas, zero dependências — os dados da sua fábrica nunca saem desta máquina.

## Limites honestos

Indicadores calculados a partir das contagens informadas. Apoia — e não substitui — seu sistema de gestão da qualidade, inspeção calibrada, auditorias internas/externas ou certificação ISO. Planos de amostragem e critérios de aceitação seguem sendo sua responsabilidade.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

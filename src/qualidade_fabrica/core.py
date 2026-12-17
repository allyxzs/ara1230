"""Core quality indicators: ppm, first-pass yield, rework, status and actions."""
DEMO_INPUT = {"processes": [{"name": "Cutting", "inspected": 12000, "defects": 36, "reworked": 24, "overdueActions": 0, "targetPpm": 3000}, {"name": "Welding", "inspected": 9800, "defects": 88, "reworked": 61, "overdueActions": 2, "targetPpm": 3000}, {"name": "Painting", "inspected": 8600, "defects": 54, "reworked": 40, "overdueActions": 1, "targetPpm": 2500}, {"name": "Assembly", "inspected": 15000, "defects": 30, "reworked": 18, "overdueActions": 0, "targetPpm": 2000}]}

def _num(p, k, lo=0):
    v = p.get(k)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or v < lo:
        raise ValueError(f"invalid {k}")
    return float(v)

def analyze_process(p):
    inspected = _num(p, "inspected", 1); defects = _num(p, "defects")
    reworked = _num(p, "reworked"); overdue = int(_num(p, "overdueActions"))
    target = _num(p, "targetPpm", 1)
    if defects > inspected or reworked > defects:
        raise ValueError("defects/reworked cannot exceed inspected/defects")
    ppm = defects / inspected * 1_000_000
    fpy = (1 - defects / inspected) * 100
    status = "green" if ppm <= target else ("amber" if ppm <= 2 * target else "red")
    score = max(0.0, 100 - max(0.0, ppm / target - 1) * 25 - overdue * 5 - (reworked / inspected * 100) * 2)
    actions = []
    if status != "green": actions.append("Open corrective action: ppm above target")
    if overdue: actions.append(f"Clear {overdue} overdue corrective action(s)")
    if defects and reworked / defects > 0.7: actions.append("High rework share: review process capability")
    return {"name": str(p.get("name", "process")), "inspected": int(inspected), "defects": int(defects),
            "ppm": round(ppm, 1), "targetPpm": target, "firstPassYieldPct": round(fpy, 3),
            "reworkPct": round(reworked / inspected * 100, 3), "overdueActions": overdue,
            "status": status, "score": round(score, 1), "actions": actions}

def analyze(data):
    procs = data.get("processes") if isinstance(data, dict) else None
    if not isinstance(procs, list) or not 1 <= len(procs) <= 50:
        raise ValueError("expected processes: 1..50 items")
    rows = [analyze_process(p) for p in procs]
    inspected = sum(r["inspected"] for r in rows); defects = sum(r["defects"] for r in rows)
    overall_ppm = round(defects / inspected * 1_000_000, 1)
    fpy = round((1 - defects / inspected) * 100, 3)
    at_risk = sum(1 for r in rows if r["status"] != "green")
    overdue = sum(r["overdueActions"] for r in rows)
    worst = max(rows, key=lambda r: r["ppm"] / r["targetPpm"])["name"]
    return {"agent": "ara1230", "referenceDate": "2026-12-17", "processes": rows,
            "summary": {"inspected": inspected, "defects": defects, "overallPpm": overall_ppm,
                        "firstPassYieldPct": fpy, "processesAtRisk": at_risk, "overdueActions": overdue, "worstProcess": worst},
            "metrics": [overall_ppm, fpy, at_risk, overdue]}

def demo():
    return analyze(DEMO_INPUT)

def grafico_svg():
    rows = demo()["processes"]; mx = max(max(r["ppm"], r["targetPpm"]) for r in rows)
    bars = []
    for i, r in enumerate(rows):
        y = 90 + i * 78; w = round(r["ppm"] / mx * 560); tw = round(r["targetPpm"] / mx * 560)
        color = {"green": "#d4a94e", "amber": "#f59e0b", "red": "#f87171"}[r["status"]]
        bars.append(f'<text x="40" y="{y+22}" fill="#d8cfba" font-size="17">{r["name"]}</text>'
                    f'<rect x="40" y="{y+32}" width="{w}" height="24" rx="8" fill="{color}"/>'
                    f'<line x1="{40+tw}" y1="{y+28}" x2="{40+tw}" y2="{y+60}" stroke="#fff" stroke-width="3"/>'
                    f'<text x="{52+w}" y="{y+51}" fill="#f4f6f8" font-size="17" font-weight="bold">{r["ppm"]} ppm</text>')
    body = "\n".join(bars)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" viewBox="0 0 900 430"><rect width="900" height="430" fill="#1d180f"/><text x="40" y="52" fill="#f4f6f8" font-size="26" font-weight="bold" font-family="sans-serif">ARA 1230 · ppm by process (white tick = target)</text>\n{body}\n</svg>\n'

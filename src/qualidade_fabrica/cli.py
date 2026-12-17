import json, os, sys
from .core import analyze, demo, grafico_svg
from .server import serve, PORTA

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 >= len(args) or args[i+1] not in ("en", "pt", "es"):
            print("--lang must be en|pt|es", file=sys.stderr); return 2
        del args[i:i+2]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"): print("ara1230 1.0.0")
        elif cmd == "demo": print(json.dumps(demo(), indent=2, ensure_ascii=False))
        elif cmd == "analyze":
            if len(args) < 2: raise ValueError("usage: analyze <file.json>")
            with open(args[1], encoding="utf-8") as f: data = json.load(f)
            print(json.dumps(analyze(data), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd == "serve": serve(int(os.environ.get("PORT", PORTA)))
        else:
            print("usage: demo | analyze <file.json> | grafico [path] | serve | --version [--lang en|pt|es]", file=sys.stderr); return 2
    except Exception as e:
        print(str(e), file=sys.stderr); return 1
    return 0

import json, sys
from .core import explore, DEMO
from .grafico import grafico_svg
from .server import serve, PORTA

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i + 1] in ("pt", "es"):
            lang = args[i + 1]
        args = args[:i] + args[i + 2:]
    cmd = args[0] if args else "help"
    try:
        if cmd == "--version":
            print("ara1318 1.0.0")
        elif cmd == "demo":
            print(json.dumps(explore(DEMO, lang), ensure_ascii=False, indent=2))
        elif cmd == "explore":
            if len(args) < 2:
                raise ValueError("usage: ara1318 explore <file.json> [--lang en|pt|es]")
            with open(args[1], encoding="utf-8") as f:
                print(json.dumps(explore(json.load(f), lang), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8", newline="\n") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve(PORTA)
        else:
            print("ARA 1318 · Personal Archive Explorer\n"
                  "usage: ara1318 demo|explore <file.json>|grafico [path]|serve|--version [--lang en|pt|es]")
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0

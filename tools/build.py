"""Write tokens.css and tokens.less from tokens.json, after checking every contrast pair.

python tools/build.py           write both files
python tools/build.py --check   only check; fails if a pair is too weak or a file is out of date
"""
import json
import sys
from pathlib import Path

TOKENS = Path(__file__).resolve().parent.parent / "tokens"
HEADER = "Generated from tokens.json by tools/build.py. Do not edit."


def luminance(color):
    parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def main():
    check = "--check" in sys.argv[1:]
    data = json.loads((TOKENS / "tokens.json").read_text(encoding="utf-8"))
    colors = {name: token["value"] for name, token in data["color"].items()}
    failed = False

    for front, back, needed in data["contrast"]:
        found = ratio(colors[front], colors[back])
        weak = found < needed
        failed |= weak
        print(f"{found:5.1f}  {front} on {back}" + (f"  TOO WEAK, needs {needed}" if weak else ""))

    items = [(name, t) for group in ("color", "size", "font") for name, t in data[group].items()]
    css = [f"/* {HEADER} */", ":root {", "  color-scheme: light;"]
    css += [f"  --ad-{name}: {t['value']}; /* {t['use']} */" for name, t in items] + ["}"]
    less = [f"// {HEADER}"] + [f"@ad-{name}: {t['value']}; // {t['use']}" for name, t in items]

    for file, lines in (("tokens.css", css), ("tokens.less", less)):
        path, text = TOKENS / file, "\n".join(lines) + "\n"
        if not check and not failed:
            path.write_text(text, encoding="utf-8", newline="\n")
        elif check and (not path.exists() or path.read_text(encoding="utf-8") != text):
            print(f"{file} is out of date: run python tools/build.py")
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

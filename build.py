import base64, os, re

tpl = open("template.html", encoding="utf-8").read()
MIME = {".png": "image/png", ".gif": "image/gif", ".jpg": "image/jpeg", ".woff2": "font/woff2"}

def datauri(path):
    ext = os.path.splitext(path)[1].lower()
    with open(path, "rb") as f:
        b = base64.b64encode(f.read()).decode()
    return f"data:{MIME[ext]};base64,{b}"

cache = {}
def repl(m):
    kind, name = m.group(1), m.group(2)
    folder = "assets" if kind == "A" else "fonts"
    path = os.path.join(folder, name)
    if path not in cache:
        cache[path] = datauri(path)
    return cache[path]

out = re.sub(r"\{\{([AF]):([^}]+)\}\}", repl, tpl)
left = re.findall(r"\{\{[^}]+\}\}", out)
assert not left, f"unresolved tokens: {left}"
open("index.html", "w", encoding="utf-8").write(out)
print("index.html:", os.path.getsize("index.html") // 1024, "KB")
print("assets embedded:", len(cache))

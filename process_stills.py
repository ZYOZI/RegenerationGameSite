from PIL import Image
import os, json, glob

S = "source"
os.makedirs("assets", exist_ok=True)
report = {}
for p in glob.glob("assets/*.png"):
    report[os.path.basename(p)] = os.path.getsize(p) // 1024

def save_png(im, name, colors=None):
    if colors:
        m = Image.Quantize.FASTOCTREE if im.mode == "RGBA" else Image.Quantize.MEDIANCUT
        im = im.quantize(colors=colors, method=m, dither=Image.Dither.FLOYDSTEINBERG)
    p = os.path.join("assets", name)
    im.save(p, optimize=True)
    report[name] = os.path.getsize(p) // 1024

def still(path, name, width, nearest=False, colors=None):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        if im.getchannel("A").getextrema()[0] == 255:
            im = im.convert("RGB")
    else:
        im = im.convert("RGB")
    h = round(im.height * width / im.width)
    im = im.resize((width, h), Image.Resampling.NEAREST if nearest else Image.Resampling.LANCZOS)
    save_png(im, name, colors)

still("мир_картинка.png", "map_hand.png", 1070, colors=24)
for src, name in [
    ("тень и свет.png", "shadow_light.png"),
    ("Амвиция.png", "ambicia.png"),
    ("Бельтем.png", "beltem.png"),
    ("божество баланса.png", "balance_god.png"),
    ("мастера баланса.png", "balance_masters.png"),
    ("двери короля.png", "king_doors.png"),
]:
    still(os.path.join(S, src), name, 720, colors=48)
for src, name in [
    ("Без названия.png", "concept_winged.png"),
    ("Без названия (1).png", "concept_king.png"),
    ("Без названия (2).png", "concept_knight.png"),
    ("Без названия (3).png", "concept_coat.png"),
    ("Без названия (4).png", "concept_pirate.png"),
    ("Без названия (1) (2).png", "concept_armor.png"),
]:
    still(os.path.join(S, src), name, 400, colors=48)
for f in ["razor", "hudgor", "aki_face"]:
    im = Image.open(f"crops/{f}.png").convert("RGB")
    im.quantize(colors=128, dither=Image.Dither.NONE).save(f"assets/{f}.png", optimize=True)
    report[f + ".png"] = os.path.getsize(f"assets/{f}.png") // 1024

json.dump(report, open("assets/report.json", "w"), ensure_ascii=False, indent=1)
for k, v in sorted(report.items()):
    print(f"{k}: {v} KB")
print("TOTAL stills:", sum(report.values()), "KB")
im = Image.open("assets/demon_sprite.png")
print("demon_sprite mode:", im.mode)

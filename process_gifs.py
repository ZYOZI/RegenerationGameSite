from PIL import Image
import os, json

S = "source"
report = json.load(open("assets/report.json"))

def process_gif(src, name, width, maxcolors=128):
    im = Image.open(os.path.join(S, src))
    frames, durations = [], []
    for i in range(im.n_frames):
        im.seek(i)
        fr = im.convert("RGB")
        h = round(fr.height * width / fr.width)
        fr = fr.resize((width, h), Image.Resampling.NEAREST)
        frames.append(fr)
        durations.append(im.info.get("duration", 120))
    # global palette from montage of up to 6 sampled frames
    sample = frames[:: max(1, len(frames) // 6)][:6]
    mw = max(f.width for f in sample)
    mh = sum(f.height for f in sample)
    montage = Image.new("RGB", (mw, mh))
    y = 0
    for f in sample:
        montage.paste(f, (0, y)); y += f.height
    pal = montage.quantize(colors=maxcolors, method=Image.Quantize.MEDIANCUT)
    qframes = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    out = os.path.join("assets", name)
    qframes[0].save(out, save_all=True, append_images=qframes[1:], duration=durations,
                    loop=0, disposal=2, optimize=False)
    report[name] = os.path.getsize(out) // 1024
    print(f"{name}: {report[name]} KB, {len(frames)} frames, {width}px, dur={durations[:3]}")
    # poster frame for fallback
    frames[0].save(os.path.join("assets", name.replace(".gif", "_poster.jpg")), quality=80)

process_gif("Черныш и рэй сидят вместе.gif", "hero.gif", 512, 96)
process_gif("корридор в замке.gif", "corridor.gif", 512, 96)
process_gif("дом джея дверь закрыта.gif", "jay.gif", 512, 96)
process_gif("pixil-gif-drawing.gif", "throne.gif", 512, 96)

json.dump(report, open("assets/report.json", "w"), ensure_ascii=False, indent=1)
print("TOTAL assets:", sum(report.values()), "KB")

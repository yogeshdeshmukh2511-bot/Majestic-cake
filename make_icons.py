import os, shutil
from PIL import Image
res = "android/app/src/main/res"
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
logo = Image.open("logo.png").convert("RGBA")
for d, s in sizes.items():
    folder = os.path.join(res, "mipmap-" + d)
    os.makedirs(folder, exist_ok=True)
    for n in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        logo.resize((s, s)).save(os.path.join(folder, n))
shutil.rmtree(os.path.join(res, "mipmap-anydpi-v26"), ignore_errors=True)
print("icons done")

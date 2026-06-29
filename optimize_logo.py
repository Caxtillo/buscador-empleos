from PIL import Image
import os

SRC = r'C:\Users\Sistemas-new\dev\public_html\NUEVA\static\img\logo-footer.png'
OPT_DIR = r'C:\Users\Sistemas-new\dev\public_html\NUEVA\static\img\opt'

os.makedirs(OPT_DIR, exist_ok=True)

img = Image.open(SRC)
print(f"Original: {img.size} mode={img.mode}  size={os.path.getsize(SRC)/1024:.1f} KB")

# Resize down (logo will be displayed at ~h-10/h-11 = 40-44px, retina 2x = 80-90px)
# Original 2990 is way too big. Target 600x132 (logo aspect)
target_w = 600
ratio = target_w / img.size[0]
new_size = (target_w, int(img.size[1] * ratio))
img_resized = img.resize(new_size, Image.LANCZOS)
print(f"Resized:  {new_size}")

# Save WebP (lossless if PNG was lossless, but we already lost via resize)
out_webp = os.path.join(OPT_DIR, 'logo-footer.webp')
img_resized.save(out_webp, 'WEBP', quality=90, method=6)
print(f"WebP 90:  {os.path.getsize(out_webp)/1024:.1f} KB  -> {out_webp}")

# Save compressed PNG fallback
out_png = os.path.join(OPT_DIR, 'logo-footer.png')
img_resized.save(out_png, 'PNG', optimize=True)
print(f"PNG opt:  {os.path.getsize(out_png)/1024:.1f} KB  -> {out_png}")

# Smaller variant for tight spaces
img_sm = img.resize((400, int(img.size[1] * 400 / img.size[0])), Image.LANCZOS)
out_sm_webp = os.path.join(OPT_DIR, 'logo-footer-sm.webp')
img_sm.save(out_sm_webp, 'WEBP', quality=88, method=6)
print(f"WebP sm:  {os.path.getsize(out_sm_webp)/1024:.1f} KB  -> {out_sm_webp}")

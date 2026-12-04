"""Photo -> ASCII portrait (brightness -> density, background removed via GrabCut)."""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
COLS, ROWS = int(sys.argv[3]), int(sys.argv[4])
MODE = sys.argv[5]

bgr = cv2.imread(src)
H, W = bgr.shape[:2]
# person segmentation
mask = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
# probable foreground: head + torso polygon
torso = np.array([[600, 100], [960, 100], [990, 520], [1250, 640], [1360, 1088], [40, 1088], [120, 760], [470, 640], [580, 520]])
cv2.fillPoly(mask, [torso], cv2.GC_PR_FGD)
# definite foreground: face, neck, shirt core
cv2.ellipse(mask, (780, 330), (130, 190), 0, 0, 360, cv2.GC_FGD, -1)
cv2.rectangle(mask, (560, 620), (1100, 1080), cv2.GC_FGD, -1)
cv2.ellipse(mask, (790, 170), (150, 70), 0, 0, 360, cv2.GC_FGD, -1)
# definite background: top corners and left window band
cv2.rectangle(mask, (0, 0), (480, 560), cv2.GC_BGD, -1)
cv2.rectangle(mask, (1080, 0), (W, 560), cv2.GC_BGD, -1)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(bgr, mask, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
fg = np.where((mask == 1) | (mask == 3), 1.0, 0.0).astype(np.float32)
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
fg = cv2.GaussianBlur(fg, (21, 21), 0)

# crop: head + shoulders, cell aspect ~0.56 (w/h)
cw_ch = 0.56
x0, x1 = 400, 1140
cw = (x1 - x0) / COLS
ch = cw / cw_ch
y0 = 50
y1 = int(y0 + ch * ROWS)
crop = bgr[y0:y1, x0:x1]
fgc = fg[y0:y1, x0:x1]

gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).astype(np.float32)
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
gray = clahe.apply(gray.astype(np.uint8)).astype(np.float32)
# emphasise features with edges
edges = cv2.Canny(cv2.GaussianBlur(crop, (5, 5), 0), 40, 110).astype(np.float32)
edges = cv2.dilate(edges, np.ones((3, 3), np.uint8))

small = cv2.resize(gray, (COLS, ROWS), interpolation=cv2.INTER_AREA) / 255.0
smallfg = cv2.resize(fgc, (COLS, ROWS), interpolation=cv2.INTER_AREA)
smalle = cv2.resize(edges, (COLS, ROWS), interpolation=cv2.INTER_AREA) / 255.0

RAMP = " .,:;i1tfLCG08@"
lines = []
for y in range(ROWS):
    row = []
    for x in range(COLS):
        f = smallfg[y, x]
        if f < 0.35:
            row.append(" ")
            continue
        v = small[y, x]
        if MODE == "sketch":
            v = 1.0 - v
            v = min(1.0, 0.10 + 0.95 * v ** 1.7 + smalle[y, x] * 0.30) * (0.5 + 0.5 * f)
        else:
            v = 0.16 + 0.84 * v ** 0.85
            v = min(1.0, v * (0.6 + 0.4 * f) + smalle[y, x] * 0.22)
        row.append(RAMP[min(len(RAMP) - 1, int(v * len(RAMP)))])
    lines.append("".join(row))
open(out, "w").write("\n".join(lines))

fnt = ImageFont.truetype("consola.ttf", 11)
cw, lh = 6, 11
im = Image.new("RGB", (COLS * cw + 20, ROWS * lh + 20), (3, 7, 18))
d = ImageDraw.Draw(im)
for i, l in enumerate(lines):
    d.text((10, 10 + i * lh), l, font=fnt, fill=(34, 211, 238))
im.save(out + ".png")

"""Make the two hero inputs from one source photo, using the SAME crop so they line up:
  assets/photo.jpg     - compressed real photo (embedded into the hero SVG)
  assets/portrait.txt  - ASCII version (background removed), revealed before the photo "decodes"

Usage: python scripts/prepare_portrait.py <photo.png> assets
"""
import sys
from pathlib import Path

import cv2
import numpy as np

COLS, ROWS = 64, 45
CROP = (330, 0, 1210, 1088)  # x0, y0, x1, y1 in the source photo (aspect ~ 348:440 panel)
OUT_W, OUT_H = 696, 880  # 2x of the 348x440 panel for sharp retina rendering

src, out = sys.argv[1], Path(sys.argv[2])
bgr = cv2.imread(src)
H, W = bgr.shape[:2]

# ---- person segmentation (GrabCut seeded with head/torso hints)
mask = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
torso = np.array([[600, 100], [960, 100], [990, 520], [1250, 640], [1360, 1088], [40, 1088],
                  [120, 760], [470, 640], [580, 520]])
cv2.fillPoly(mask, [torso], cv2.GC_PR_FGD)
cv2.ellipse(mask, (780, 330), (130, 190), 0, 0, 360, cv2.GC_FGD, -1)
cv2.rectangle(mask, (560, 620), (1100, 1080), cv2.GC_FGD, -1)
cv2.ellipse(mask, (790, 170), (150, 70), 0, 0, 360, cv2.GC_FGD, -1)
cv2.rectangle(mask, (0, 0), (480, 560), cv2.GC_BGD, -1)
cv2.rectangle(mask, (1080, 0), (W, 560), cv2.GC_BGD, -1)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(bgr, mask, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
fg = np.where((mask == 1) | (mask == 3), 1.0, 0.0).astype(np.float32)
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
fg = cv2.GaussianBlur(fg, (21, 21), 0)

x0, y0, x1, y1 = CROP
crop = bgr[y0:y1, x0:x1]
fgc = fg[y0:y1, x0:x1]

# ---- photo
photo = cv2.resize(crop, (OUT_W, OUT_H), interpolation=cv2.INTER_AREA)
cv2.imwrite(str(out / "photo.jpg"), photo, [cv2.IMWRITE_JPEG_QUALITY, 80, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])

# ---- ASCII (sketch style: darker = denser glyph)
gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
gray = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8)).apply(gray).astype(np.float32)
edges = cv2.dilate(cv2.Canny(cv2.GaussianBlur(crop, (5, 5), 0), 40, 110), np.ones((3, 3), np.uint8)).astype(np.float32)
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
        v = 1.0 - small[y, x]
        v = min(1.0, 0.10 + 0.95 * v ** 1.7 + smalle[y, x] * 0.30) * (0.5 + 0.5 * f)
        row.append(RAMP[min(len(RAMP) - 1, int(v * len(RAMP)))])
    lines.append("".join(row))
(out / "portrait.txt").write_text("\n".join(lines))
print("photo.jpg", (out / "photo.jpg").stat().st_size // 1024, "KB;", f"portrait.txt {COLS}x{ROWS}")

"""Rectify a vendor front/rear photo onto the face frame (mm) and draw a mm grid for reading feature centres.

usage: python -I rectify.py <image> <out.png> <W_mm> <H_mm> <px_per_mm> x_tl,y_tl x_tr,y_tr x_br,y_br x_bl,y_bl [grid_mm]
Corners are the body outline corners in image pixels. Output y is flipped to image convention; the grid labels
are face-frame mm (origin bottom-left, y up). Vendor images stay in the scratchpad; only this script is kept.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw


def homography(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    _, _, vt = np.linalg.svd(np.array(A, float))
    return vt[-1].reshape(3, 3) / vt[-1][-1]


def main():
    img, out, W, H, s = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    pts = [tuple(map(float, p.split(","))) for p in sys.argv[6:10]]
    g = float(sys.argv[10]) if len(sys.argv) > 10 else 10
    dst = [(0, 0), (W * s, 0), (W * s, H * s), (0, H * s)]
    Hm = homography(dst, pts)  # output -> input
    im = Image.open(img).convert("RGB")
    ow, oh = int(W * s), int(H * s)
    r = im.transform((ow, oh), Image.PERSPECTIVE, tuple(Hm.flatten()[:8]), Image.BICUBIC)
    d = ImageDraw.Draw(r)
    k = 0
    while k * g <= W:
        x = k * g * s
        d.line([(x, 0), (x, oh)], fill=(255, 0, 0) if k % 5 == 0 else (255, 190, 190))
        if k % 5 == 0:
            d.text((x + 1, 1), str(int(k * g)), fill=(255, 0, 0))
        k += 1
    k = 0
    while k * g <= H:
        y = oh - k * g * s
        d.line([(0, y), (ow, y)], fill=(0, 0, 255) if k % 5 == 0 else (190, 190, 255))
        if k % 5 == 0:
            d.text((1, y - 10), str(int(k * g)), fill=(0, 0, 255))
        k += 1
    r.save(out)


if __name__ == "__main__":
    main()

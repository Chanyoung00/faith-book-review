# #19 사진 다듬기: raw/<이름>.jpg → img/19/<이름>.jpg (16:9, 3840x2160). 글자(화면 높이 38~64%)와 겹치지 않게 자리만 옮기고 어두운 것은 조금 밝힘
from PIL import Image
import numpy as np, sys
Image.MAX_IMAGE_PIXELS = None
D = "/home/claude/bookv2/img/19"; W, H = 3840, 2160
# 이름: (x0, y0, 너비비율, 감마)  너비비율 w → 높이는 16:9로 정해짐. 화면 밖으로 나가면 가장자리 색으로 채움(단색 배경만)
S = {"sandhand": (0, .04, 1, 1), "houselight": (.10, 0, .85, .8), "dictpage": (0, .08, 1, 1), "ink": (0, .06, 1, 1), "smalltown": (0, .06, 1, .62),
     "manhattan": (0, .09, 1, .85), "chapel": (0, 0, 1, .75), "bookglass": (0, 0, 1, .85), "brothers": (0, -.24, 1, .85), "listeners": (0, .05, 1, .9),
     "road": (0, .25, 1, .85), "porch": (-.10, -.34, 1.24, .72), "soilhands": (0, .12, 1, 1), "scale": (0, .08, 1, .78), "doorslit": (.02, .06, .98, .75),
     "corridor": (0, .14, 1, .85), "lonelychair": (0, .10, 1, .62), "archdoor": (0, .08, 1, .85), "sheep": (0, .15, 1, .9), "fogtrees": (0, .02, 1, .9),
     "fieldlantern": (0, 0, 1, .78), "coins": (0, .08, 1, .9), "footprints": (0, .08, 1, 1), "cross": (.031, .202, .82, .9), "oldroom": (0, .08, 1, .8),
     "halfdoor": (-.30, .0, 1, .75), "oldglasses": (0, .15, 1, .9), "scroll": (0, .02, 1, .9), "chapellight": (0, .06, 1, .7),
     "pew": (0, .1, 1, .85), "gift": (0, .0, 1, .8), "rainwindow": (0, .06, 1, .75), "feast": (0, .05, 1, .85), "farmer": (0, .10, 1, .9)}
def make(n):
    x, y, w, g = S[n]; im = Image.open(f"{D}/raw/{n}.jpg").convert("RGB"); iw, ih = im.size
    cw = w * iw; ch = cw * 9 / 16; x0, y0 = x * iw, y * ih
    if y0 + ch > ih and y >= 0 and w <= 1: y0 = max(0, ih - ch)
    if x0 < 0 or y0 < 0 or x0 + cw > iw + 1 or y0 + ch > ih + 1:       # 단색 배경 늘리기
        s = W / cw; sm = im.resize((max(1, int(iw * s)), max(1, int(ih * s))), Image.LANCZOS); a = np.asarray(sm)
        ox, oy = int(-x0 * s), int(-y0 * s)
        ys = np.clip(np.arange(H) - oy, 0, a.shape[0] - 1); xs = np.clip(np.arange(W) - ox, 0, a.shape[1] - 1)
        # 늘린 곳이 줄무늬가 되지 않도록 가장자리 30픽셀 평균을 흐려서 씀
        import cv2
        out = a[ys][:, xs].copy(); bl = cv2.GaussianBlur(cv2.resize(out, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 14)
        bl = cv2.resize(bl, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        ins = np.zeros((H, W), np.float32); yy0, yy1 = max(0, oy), min(H, oy + a.shape[0]); xx0, xx1 = max(0, ox), min(W, ox + a.shape[1]); ins[yy0:yy1, xx0:xx1] = 1
        pad = cv2.copyMakeBorder(ins, 200, 200, 200, 200, cv2.BORDER_REPLICATE)
        m = cv2.GaussianBlur(cv2.erode(pad, np.ones((121, 121), np.uint8)), (0, 0), 30)[200:-200, 200:-200, None]
        rng = np.random.default_rng(3); grain = rng.normal(0, 2.0, (H, W, 1)).astype(np.float32)
        r = np.clip(out.astype(np.float32) * m + (bl + grain) * (1 - m), 0, 255).astype(np.uint8); o = Image.fromarray(r)
    else:
        o = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    if g != 1:
        lut = [int(round(255 * (i / 255) ** g)) for i in range(256)] * 3; o = o.point(lut)
    o.save(f"{D}/{n}.jpg", quality=94)
if __name__ == "__main__":
    for n in (sys.argv[1:] or S): make(n)

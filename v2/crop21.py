# #21 사진 다듬기: raw/<이름>.jpg → img/21/<이름>.jpg (16:9, 3840x2160). 글자(화면 높이 38~64%)와 겹치지 않게 자리만 옮기고 어두운 것은 조금 밝힘
from PIL import Image
import numpy as np, sys
Image.MAX_IMAGE_PIXELS = None
D = "/home/claude/bookv2/img/21"; W, H = 3840, 2160
# 이름: (x0, y0, 너비비율, 감마)  너비비율 w → 높이는 16:9로 정해짐. 화면 밖으로 나가면 가장자리 색으로 채움(단색 배경만)
S = {"steam": (0, .02, 1, 1.15), "watch": (0, .05, 1, 1.15), "types": (0, .08, 1, .75), "gavel": (0, .24, 1, .9), "cannon": (0, .25, 1, 1.3), "cotton": (0, 0, 1, 1.15),
     "house": (0, -.02, 1, .85), "predawn": (0, .05, 1, .9), "hanok": (0, .1, 1, 1.1), "wheel": (0, .1, 1, 1.1), "gear": (0, 0, 1, .85), "hall": (0, .25, 1, .85),
     "stream": (0, .1, 1, 1), "stage": (0, .1, 1, .95), "rings": (0, 0, 1, .9), "valley": (0, 0, 1, .9), "sunfloor": (0, .15, 1, 1.1), "match": (.3, 0, 1, 1),
     "candles": (0, -.187, 1, .9), "plaster": (0, .05, .72, .95), "firstlight": (0, -.12, 1, .9), "deer": (0, -.1, 1, .9), "clock": (.28, .08, 1, 1), "desert": (0, .05, 1, .95),
     "clasped": (0, -.13, 1, .7), "papers": (0, .1, 1, .9), "mist": (0, 0, 1, 1.05), "nighttrain": (0, .08, 1, .9), "knocker": (0, .05, 1, .95), "lantern": (0, .05, 1, .95),
     "fork": (0, .1, 1, 1.05), "chair": (0, .22, 1, 1.4), "kneel": (0, -.03, 1, .95)}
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

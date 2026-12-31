# #25 사진 다듬기: raw/<이름>.jpg → img/25/<이름>.jpg (16:9, 3840x2160). 글자(화면 높이 38~64%)와 겹치지 않게 자리만 옮기고 밝기만 조절함
from PIL import Image
import numpy as np, sys, cv2
Image.MAX_IMAGE_PIXELS = None
D = "/home/claude/bookv2/img/25"; W, H = 3840, 2160
# 이름: (x0, y0, 너비비율, 감마)  너비비율 w → 높이는 16:9로 정해짐. 화면 밖으로 나가면 가장자리 색으로 채움(단색 배경만)
S = {"cosmos": (0, .1, 1, .85), "gears": (0, .08, 1, 1.6), "geometry": (0, .08, 1, 1.5), "night": (-.18, .08, 1, 1), "memorial": None, "needle": (-.22, .02, 1, .95), "desk": (.2, .32, .8, 1.2),
     "letters": (.22, .457, .64, 1.8), "smallman": (.02, .22, .7, 1.35), "reed": (0, .1, 1, 1.7), "tree": (0, -.08, 1, .82), "room": (.04, .235, .9, 1.1), "carnival": (0, -.38, 1, .95), "cliff": (0, .05, 1, 1.25),
     "abyss": (0, 0, 1, .95), "vessel": (0, .2, .8, 1.1), "beam": (-.18, .02, 1, 1.1), "dice": (-.57, -.05, 1.3, 1), "hearth": (0, -.05, 1, 1.1), "pray": (0, 0, 1, .92), "stairs": (0, .08, 1, 1.2),
     "cross": (-.28, .25, 1, .85), "path": (0, .1, 1, 1.3), "scraps": (0, .08, 1, 1.4), "typewriter": (0, .1, 1, 1.25), "salon": (.125, -.05, 1.2, .85), "scale": (0, .12, 1, .82), "compass": (0, .08, 1, 1.4),
     "sword": (0, .1, 1, 1.25), "window": (0, .1, 1, 1.5), "forest": (0, .1, 1, 1), "olive": (0, .1, 1, 1.25)}
def memorial():
    # 자필 원고의 "Feu(불) · Dieu d'Abraham …" 줄을 화면 위쪽에 두고, 글자와 진행 막대가 놓일 자리는 종이색만 남김
    im = Image.open(f"{D}/raw/memorial.jpg").convert("RGB"); a = np.asarray(im.crop((20, 215, 1235, 215 + 683))); a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC)
    paper = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8)), (0, 0), 40).astype(np.float32)
    y = np.arange(H) / H; m = np.maximum(np.clip((y - .345) / .05, 0, 1), np.clip((.115 - y) / .03, 0, 1)); m = (m * m * (3 - 2 * m) * .93)[:, None, None]
    o = a.astype(np.float32) * (1 - m) + paper * m
    o = 255 * (o / 255) ** 2.3
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
def make(n):
    if n == "memorial": memorial().save(f"{D}/{n}.jpg", quality=94); return
    x, y, w, g = S[n]; im = Image.open(f"{D}/raw/{n}.jpg").convert("RGB"); iw, ih = im.size
    if n == "cross":                    # 왼쪽으로 모자란 하늘과 풀은 사진을 거울처럼 이어서 채움(십자가를 글자 오른쪽으로 옮기려고)
        a = np.asarray(im); k = int(.3 * iw); im = Image.fromarray(np.hstack([a[:, :k][:, ::-1], a])); im = im.crop((0, 0, iw, ih)); x = 0
        a = np.asarray(im); im = Image.fromarray(np.vstack([a, np.repeat(cv2.blur(a[-40:], (301, 1))[-1:], int(.12 * ih), 0)])); ih = im.size[1]; y = .25 * ih / 1.12 / ih   # 아래쪽 검은 땅만 늘려 가로대를 글자 위로 올림
    cw = w * iw; ch = cw * 9 / 16; x0, y0 = x * iw, y * ih
    if y0 + ch > ih and y >= 0 and w <= 1: y0 = max(0, ih - ch)
    if x0 < 0 or y0 < 0 or x0 + cw > iw + 1 or y0 + ch > ih + 1:       # 단색 배경 늘리기
        s = W / cw; sm = im.resize((max(1, int(iw * s)), max(1, int(ih * s))), Image.LANCZOS); a = np.asarray(sm)
        ox, oy = int(-x0 * s), int(-y0 * s)
        ys = np.clip(np.arange(H) - oy, 0, a.shape[0] - 1); xs = np.clip(np.arange(W) - ox, 0, a.shape[1] - 1)
        out = a[ys][:, xs].copy(); bl = cv2.GaussianBlur(cv2.resize(out, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 14)
        bl = cv2.resize(bl, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        ins = np.zeros((H, W), np.float32); yy0, yy1 = max(0, oy), min(H, oy + a.shape[0]); xx0, xx1 = max(0, ox), min(W, ox + a.shape[1])
        if xx1 > W - 9: xx1 = W
        ins[yy0:yy1, xx0:xx1] = 1
        pad = cv2.copyMakeBorder(ins, 200, 200, 200, 200, cv2.BORDER_REPLICATE)
        m = cv2.GaussianBlur(cv2.erode(pad, np.ones((121, 121), np.uint8)), (0, 0), 30)[200:-200, 200:-200, None]
        rng = np.random.default_rng(3); grain = rng.normal(0, 2.0, (H, W, 1)).astype(np.float32)
        o = Image.fromarray(np.clip(out.astype(np.float32) * m + (bl + grain) * (1 - m), 0, 255).astype(np.uint8))
    else:
        o = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    if n == "scraps":                   # 편지 속 이름과 문장이 읽히지 않도록 글씨를 흐림
        a = np.asarray(o); o = Image.fromarray(cv2.GaussianBlur(a, (0, 0), 13))
    if g != 1:
        lut = [int(round(255 * (i / 255) ** g)) for i in range(256)] * 3; o = o.point(lut)
    o.save(f"{D}/{n}.jpg", quality=94)
if __name__ == "__main__":
    for n in (sys.argv[1:] or S): make(n)

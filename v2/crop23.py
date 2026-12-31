# #23 사진 다듬기: raw/<이름>.jpg → img/23/<이름>.jpg (16:9, 3840x2160). 글자(화면 높이 38~64%)와 겹치지 않게 자리만 옮기고 어두운 것은 조금 밝힘
from PIL import Image
import numpy as np, sys
Image.MAX_IMAGE_PIXELS = None
D = "/home/claude/bookv2/img/23"; W, H = 3840, 2160
# 이름: (x0, y0, 너비비율, 감마)  너비비율 w → 높이는 16:9로 정해짐. 화면 밖으로 나가면 가장자리 색으로 채움(단색 배경만)
S = {"tailor": (0, 0, 1, .85), "loom": (0, .1, 1, 1.15), "bottles": (0, .1, 1, 1), "street": (0, .02, 1, .72), "windows": (0, .02, 1, .8), "winter": (0, .06, 1, 1.15), "scaffold": (0, 0, 1, 1),
     "press": (0, .08, 1, .9), "flock0": (0, 0, 1, 1.05), "miletus": (0, .0, 1, 1.55), "path": (0, 0, 1, 1), "hourglass": (0, .1, 1, 1.1), "embers": (0, .1, 1, .9), "glass": (0, .09, 1, .85),
     "sheep": (0, -.15, 1, .95), "doors": (0, .08, 1, .95), "chairs": (0, 0, 1, 1.35), "cups": (-.125, -.08, 1.25, 1.2), "bench": (0, 0, 1, 1.4), "hands": (0, .05, 1, 1.15), "crossdusk": (0, .1, 1, .75),
     "village": (0, 0, 1, 1), "pulpit": (0, .08, 1, 1.2), "rider": (0, 0, 1, .95), "fireside": (.24, .31, .76, .75), "candle": (0, .156, 1, .85), "rain": (0, .08, 1, .8), "pen": (0, .156, 1, 1.4),
     "bread": (0, -.1, 1, 1.1), "door": (0, .1, 1, 1.05), "dawnflock": (0, .08, 1, 1.05)}
HIDE = [(196, 832, 286, 908), (1034, 822, 1126, 908), (2750, 814, 2842, 902), (3604, 812, 3704, 902), (552, 1392, 752, 1430), (1452, 1394, 1564, 1434), (2312, 1400, 2424, 1436), (2342, 1108, 2398, 1132)]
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
        ins = np.zeros((H, W), np.float32); yy0, yy1 = max(0, oy), min(H, oy + a.shape[0]); xx0, xx1 = max(0, ox), min(W, ox + a.shape[1])
        if xx1 > W - 9: xx1 = W          # 몇 픽셀 모자란 가장자리는 흐리지 않음
        ins[yy0:yy1, xx0:xx1] = 1
        pad = cv2.copyMakeBorder(ins, 200, 200, 200, 200, cv2.BORDER_REPLICATE)
        m = cv2.GaussianBlur(cv2.erode(pad, np.ones((121, 121), np.uint8)), (0, 0), 30)[200:-200, 200:-200, None]
        rng = np.random.default_rng(3); grain = rng.normal(0, 2.0, (H, W, 1)).astype(np.float32)
        r = np.clip(out.astype(np.float32) * m + (bl + grain) * (1 - m), 0, 255).astype(np.uint8); o = Image.fromarray(r)
    else:
        o = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    if g != 1:
        lut = [int(round(255 * (i / 255) ** g)) for i in range(256)] * 3; o = o.point(lut)
    if n == "doors":                    # 문패 번호와 우편함 스티커를 흐리게
        for b in HIDE: o.paste(o.crop(b).resize((max(1, (b[2] - b[0]) // 40), max(1, (b[3] - b[1]) // 40)), Image.BOX).resize((b[2] - b[0], b[3] - b[1]), Image.BICUBIC), b[:2])
    if n == "flock0":                   # 목동 얼굴은 알아볼 수 없게 흐리게
        from PIL import ImageDraw, ImageFilter
        m = Image.new("L", o.size, 0); ImageDraw.Draw(m).ellipse((938, 1012, 1000, 1142), fill=255)
        o = Image.composite(o.filter(ImageFilter.GaussianBlur(8)), o, m.filter(ImageFilter.GaussianBlur(5)))
    o.save(f"{D}/{n}.jpg", quality=94)
if __name__ == "__main__":
    for n in (sys.argv[1:] or S): make(n)

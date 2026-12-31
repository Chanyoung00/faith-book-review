# #24 사진 다듬기: raw/<이름>.jpg → img/23/<이름>.jpg (16:9, 3840x2160). 글자(화면 높이 38~64%)와 겹치지 않게 자리만 옮기고 어두운 것은 조금 밝힘
from PIL import Image
import numpy as np, sys
Image.MAX_IMAGE_PIXELS = None
D = "/home/claude/bookv2/img/24"; W, H = 3840, 2160
# 이름: (x0, y0, 너비비율, 감마)  너비비율 w → 높이는 16:9로 정해짐. 화면 밖으로 나가면 가장자리 색으로 채움(단색 배경만)
S = {"coals": (0, .1, 1, 1.1), "smoke": (0, .156, 1, .95), "chapel": (.27, .1, .7, 1), "grove": (.2, .12, .78, .95), "pews": (0, .08, 1, 1), "waves": (0, 0, 1, 1.35), "fog": (0, 0, 1, 1.15),
     "lamp": (-.12, .02, 1, 1), "window": (0, .09, 1, 1.1), "strings": (0, 0, 1, .92), "sail": (0, .2, .62, 1), "library": (0, .05, 1, .85), "signpost": (0, 0, 1, 1.7), "handsup": (0, -.2, 1, 1.25),
     "palm": (0, .08, 1, .7), "blossom": (.42, .1, .58, 1.2), "fruit": (0, 0, 1, 1.25), "honey": (0, .38, 1, 1), "mirror": (.06, 0, .88, 1.35), "gate": (.3, .2, .7, .85), "field": (0, .1, 1, .95),
     "coin": (0, .33, .79, .95), "table": (0, .1, 1, 1.15), "letter": (.18, .1, .82, 1.05), "roots": (0, .08, 1, .85), "sieve": (0, .05, 1, 1.2), "chain": (0, .08, 1, 1), "bell": (0, .2, 1, 1.15),
     "magnify": (0, .1, 1, 1.1), "lantern": (0, 0, 1, 1), "orchard": (0, .1, 1, .88), "dawn": (0, .1, 1, 1.1)}
LOGO = [(970, 1196, 1096, 1296), (2016, 1456, 2140, 1612), (1348, 938, 1416, 990), (1866, 1356, 1944, 1490), (1430, 716, 1490, 800)]   # 의자 위 책 표지의 상표 자리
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
    if n == "pews":                     # 책 표지의 상표(밝은 글자)를 둘레 색으로 메움
        import cv2
        a = np.asarray(o).copy(); g_ = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY); m = np.zeros_like(g_)
        for x0, y0, x1, y1 in LOGO:
            q = g_[y0:y1, x0:x1]; m[y0:y1, x0:x1] = (q > np.median(q) + 9).astype(np.uint8) * 255
            if x0 == 2016:              # 책 오른쪽 가장자리 밖(받침대)은 건드리지 않음
                yy, xx = np.mgrid[y0:y1, x0:x1]; m[y0:y1, x0:x1][xx > 2020 + (yy - 1284) * .397 - 12] = 0
        m = cv2.dilate(m, np.ones((7, 7), np.uint8)); o = Image.fromarray(cv2.inpaint(a, m, 7, cv2.INPAINT_TELEA))
    o.save(f"{D}/{n}.jpg", quality=94)
if __name__ == "__main__":
    for n in (sys.argv[1:] or S): make(n)

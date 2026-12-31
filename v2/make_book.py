#!/usr/bin/env python3
"""신앙 서적 리뷰 (새 양식) — 기독교 사상사 양식을 따른 2K 롱폼 생성기
전체 화면 사진 + 천천히 움직이는 카메라 + 카드 1장 = 1문장(한/영) + 낮은 오르골 찬송가
사용법: python3 make_book.py cards_01.py [--frames]
"""
import os, sys, json, subprocess, importlib.util, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cards", sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
EP, BOOK, PARTS, CARDS = C.EP, C.BOOK, C.PARTS, C.CARDS
CREDITS = getattr(C, "CREDITS", {}); ORIG = getattr(C, "ORIG", None); MUSIC = getattr(C, "MUSIC", {"hymn": "amazing_grace", "seed": EP})
LONG = getattr(C, "LONG", {})
IMG = f"{BASE}/img/{EP:02d}"; WD = f"{BASE}/work{EP:02d}"; os.makedirs(WD, exist_ok=True)

W, H, FPS = 2560, 1440, 30
FD = "/usr/share/fonts/opentype/noto/"
def F(name, size): return ImageFont.truetype(FD + name, size, index=1)
ACC, CREAM, MUTED = (156, 196, 226), (244, 241, 234), (200, 206, 214)     # 포인트색: 은은한 하늘빛 (리뷰 시리즈 표식)
SERIES = f"신앙 서적 리뷰 #{EP}  ·  Faith Book Review"

# ---------- 카드 길이 ----------
def card_dur(c):
    no, bg, part, ko, en, kind = c
    n = len(ko.replace("\n", "").replace(" ", ""))
    d = 3.0 + 0.155 * n
    if kind == "title": d = 6.5
    if kind == "book": d = 8.0
    if kind == "label": d = 5.0
    if no in LONG: d = LONG[no]
    return round(min(max(d, 4.8), 9.5), 2)
DURS = [card_dur(c) for c in CARDS]; TOTAL = round(sum(DURS), 2)

# ---------- 배경 (사상사와 같은 시네마 톤: 채도↓, 어둡게, 비네팅) ----------
def cover(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; return im.crop((l, t, l + w, t + h))
def tone(im):
    im = ImageEnhance.Color(im).enhance(0.55)
    a = np.asarray(im).astype(np.float32) / 255
    a = a * np.array([1.0, 0.99, 0.96])
    a = 0.05 + a * 0.52
    y = np.linspace(-1, 1, a.shape[0])[:, None]; x = np.linspace(-1, 1, a.shape[1])[None, :]
    vig = np.clip(1 - 0.42 * (x ** 2 * 0.8 + y ** 2), 0.35, 1)[..., None]
    band = 1 - 0.38 * np.exp(-((y / 0.42) ** 2))[..., None] * np.exp(-((x / 0.9) ** 2))[..., None]
    return Image.fromarray((np.clip(a * vig * band, 0, 1) * 255).astype(np.uint8))
def prep_bg(name):
    out = f"{WD}/bg_{name}.png"
    if os.path.exists(out): return out
    TW, TH = 3840, 2160
    if name == "ORIG" and not (ORIG and os.path.exists(f"{IMG}/{ORIG['file']}")):
        return prep_bg(ORIG.get("fallback", "oldbook"))      # 원본 책 사진이 아직 없으면 임시 배경
    if name == "ORIG":                      # 원어 원본 책: 흐린 어두운 배경 위에 실제 책(표지/속표지)을 가운데
        src = Image.open(f"{IMG}/{ORIG['file']}")
        if src.mode in ("L", "LA", "1"):    # 흑백 스캔은 옛 종이 빛깔로
            from PIL import ImageOps
            src = ImageOps.colorize(src.convert("L"), black=(38, 28, 20), white=(232, 220, 194))
        src = src.convert("RGB")
        back = tone(cover(src, TW, TH).filter(ImageFilter.GaussianBlur(40)))
        back = ImageEnhance.Brightness(back).enhance(0.55)
        r = min(TH * 0.64 / src.height, TW * 0.62 / src.width, 3.0); bh = int(src.height * r)
        bk = src.resize((int(src.width * r), bh), Image.LANCZOS)
        if r > 1.5: bk = bk.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        bk = ImageEnhance.Color(bk).enhance(0.85)
        x, y = (TW - bk.width) // 2, int(TH * 0.09) + (int(TH * 0.64) - bh) // 2
        sh = Image.new("L", (TW, TH), 0); ImageDraw.Draw(sh).rectangle((x + 30, y + 40, x + bk.width + 30, y + bh + 40), fill=200)
        back = Image.composite(Image.new("RGB", (TW, TH), (0, 0, 0)), back, sh.filter(ImageFilter.GaussianBlur(50)))
        back.paste(bk, (x, y)); back.save(out); return out
    im = cover(Image.open(f"{IMG}/{name}.jpg").convert("RGB"), TW, TH)
    tone(im).save(out); return out

# ---------- 자막 ----------
def en_wrap(d, en, fe, maxw=1900):
    if "\n" in en: return [x for part in en.split("\n") for x in en_wrap(d, part, fe, maxw)]   # 직접 정한 줄바꿈
    words, lines, cur = en.split(" "), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fe) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines
def text_png(c, path):
    no, bg, part, ko, en, kind = c
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind == "title":
        f1 = F("NotoSerifCJK-Black.ttc", 160); f2 = F("NotoSerifCJK-Regular.ttc", 52); f0 = F("NotoSansCJK-Medium.ttc", 44)
        d.text((W // 2, H // 2 - 160), f"신앙 서적 리뷰  #{EP}", font=f0, fill=ACC, anchor="mm")
        d.line([(W // 2 - 60, H // 2 - 110), (W // 2 + 60, H // 2 - 110)], fill=ACC, width=3)
        d.text((W // 2, H // 2 + 5), ko, font=f1, fill=CREAM, anchor="mm")
        d.text((W // 2, H // 2 + 145), en, font=f2, fill=MUTED, anchor="mm")
    elif kind == "book":                    # 원본 책 아래 캡션
        fk = F("NotoSerifCJK-Bold.ttc", 60); fe = F("NotoSerifCJK-Regular.ttc", 42)
        d.text((W // 2, H - 250), ko, font=fk, fill=CREAM, anchor="mm")
        d.text((W // 2, H - 180), en, font=fe, fill=MUTED, anchor="mm")
    else:
        lines = ko.split("\n")
        size = {"q": 78, "quote": 84, "final": 92, "label": 86}[kind]; fname = "NotoSerifCJK-Bold.ttc"
        while size > 52 and max(d.textlength(l, font=F(fname, size)) for l in lines) > 2000: size -= 2
        fk = F(fname, size); fe = F("NotoSerifCJK-Regular.ttc", 46); lh = int(size * 1.48)
        en_lines = en_wrap(d, en, fe)
        total = len(lines) * lh + 56 + len(en_lines) * 64
        y = (H - total) // 2 + 10
        for i, l in enumerate(lines):
            col = ACC if (kind == "label" and i == 0) else CREAM
            d.text((W // 2, y + lh // 2), l, font=fk, fill=col, anchor="mm"); y += lh
        y += 20; d.line([(W // 2 - 40, y), (W // 2 + 40, y)], fill=ACC, width=3); y += 36
        for l in en_lines:
            d.text((W // 2, y + 32), l, font=fe, fill=MUTED, anchor="mm"); y += 64
    sh = im.filter(ImageFilter.GaussianBlur(14)); s2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s2.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.85)))
    Image.alpha_composite(s2, im).save(path)

# ---------- 고정 요소: 시리즈 표시 + 책 제목 + 읽기 진행 바 + 사진 출처 ----------
def chrome_png(part, bg, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((90, 80), SERIES, font=F("NotoSansCJK-Medium.ttc", 34), fill=ACC + (200,), anchor="lm")
    d.text((W - 90, 80), f"『{BOOK['ko']}』 {BOOK['author_ko']}", font=F("NotoSansCJK-Medium.ttc", 32), fill=(190, 198, 208, 170), anchor="rm")
    x0, x1, yb = 760, 1800, 1335; n = len(PARTS)
    X = lambda i: x0 + (x1 - x0) * i / (n - 1)
    d.line([(x0, yb), (x1, yb)], fill=ACC + (110,), width=3)
    fs = F("NotoSansCJK-Medium.ttc", 26)
    for i, lab in enumerate(PARTS):
        d.line([(X(i), yb - 9), (X(i), yb + 9)], fill=ACC + (150,), width=2)
        d.text((X(i), yb + 34), lab, font=fs, fill=(200, 206, 214, 175 if i != part else 235), anchor="mm")
    if part is not None:
        d.line([(x0, yb), (X(part), yb)], fill=ACC + (235,), width=5)
        d.ellipse([X(part) - 11, yb - 11, X(part) + 11, yb + 11], fill=ACC + (255,))
    cr = ORIG.get("credit") if bg == "ORIG" else ((CREDITS[bg][1:] if CREDITS[bg].startswith("=") else f"Photo: {CREDITS[bg]} / Unsplash") if bg in CREDITS else None)   # "="로 시작하면 적힌 그대로
    if cr: d.text((W - 60, H - 50), cr, font=F("NotoSansCJK-Regular.ttc", 22), fill=(190, 190, 190, 150), anchor="rm")
    im.save(path)

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def shots():
    out = []
    for i, c in enumerate(CARDS):
        if out and out[-1]["bg"] == c[1] and out[-1]["part"] == c[2]: out[-1]["idx"].append(i)
        else: out.append({"bg": c[1], "part": c[2], "idx": [i]})
    return out

def _cv2():
    try: import cv2
    except ImportError:                     # 새 작업 공간에 없으면 설치
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "opencv-python-headless"], check=True); import cv2
    cv2.setNumThreads(1); return cv2

def _enc(crf): return ["-c:v", "libx264", "-profile:v", "high", "-preset", "veryfast", "-crf", f"{crf:.1f}", "-maxrate", "9000k", "-bufsize", "9000k",
                       "-g", "15", "-bf", "2", "-flags", "+cgop", "-pix_fmt", "yuv420p", "-r", str(FPS), "-video_track_timescale", "15360"]

def _roi(png):
    """투명 PNG에서 글자가 있는 부분만 잘라 (y0,y1,x0,x1, 색x투명도, 1-투명도) 로. 화면 전체를 섞지 않아 빠름."""
    a = np.asarray(Image.open(png).convert("RGBA")); al = a[..., 3]; rows = np.where(al.any(1))[0]; out = []
    if len(rows) == 0: return out
    cuts = np.where(np.diff(rows) > 24)[0]
    for y0, y1 in zip([rows[0], *rows[cuts + 1]], [*rows[cuts], rows[-1]]):
        cols = np.where(al[y0:y1 + 1].any(0))[0]; cc = np.where(np.diff(cols) > 200)[0]
        for x0, x1 in zip([cols[0], *cols[cc + 1]], [*cols[cc], cols[-1]]):
            r = a[y0:y1 + 1, x0:x1 + 1]; A = r[..., 3:4].astype(np.float32) / 255
            out.append((int(y0), int(y1) + 1, int(x0), int(x1) + 1, np.round(r[..., :3] * A).astype(np.uint8),
                        np.repeat(np.round((1 - A) * 255).astype(np.uint8), 3, 2)))
    return out

def shot_frames(k, s, n0=0, n1=None):
    """장면 k의 화면을 차례로 만든다: 배경 천천히 확대·축소(OpenCV) + 고정 요소 + 자막 페이드 + 장면 앞뒤 어둡게."""
    cv2 = _cv2(); D = round(sum(DURS[i] for i in s["idx"]), 3); N = int(round(D * FPS))
    bg = np.asarray(Image.open(prep_bg(s["bg"])).convert("RGB")); sh, sw = bg.shape[:2]
    pw = int(round(W * 1.07 / 2) * 2); ph = int(round(pw * sh / sw)); src = cv2.resize(bg, (pw, ph), interpolation=cv2.INTER_AREA)
    ch = f"{WD}/chrome_{k}.png"; chrome_png(s["part"], s["bg"], ch); chrome = _roi(ch); texts, t = [], 0.0
    for i in s["idx"]:
        tp = f"{WD}/t{i+1:02d}.png"; text_png(CARDS[i], tp); texts.append((t + 0.25, t + DURS[i] - 0.75, _roi(tp))); t += DURS[i]
    for n in range(n0, N if n1 is None else min(n1, N)):
        u = n / N; z = 1 + 0.07 * u if k % 2 == 0 else 1.07 - 0.07 * u
        if s["bg"] == "ORIG": z = 1 + 0.035 * u
        g = pw / W / z; M = np.float32([[g, 0, (pw - W * g) / 2 + (g - 1) / 2], [0, g, (ph - H * g) / 2 + (g - 1) / 2]])
        f = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        for y0, y1, x0, x1, pre, inv in chrome:
            f[y0:y1, x0:x1] = cv2.add(cv2.multiply(f[y0:y1, x0:x1], inv, scale=1 / 255), pre)
        tm = n / FPS
        for a_, b_, rois in texts:
            v = min(1.0, max(0.0, (tm - a_) / 0.8)) * min(1.0, max(0.0, 1 - (tm - b_) / 0.7))
            if v <= 0: continue
            for y0, y1, x0, x1, pre, inv in rois:
                r = f[y0:y1, x0:x1]; c = cv2.add(cv2.multiply(r, inv, scale=1 / 255), pre)
                f[y0:y1, x0:x1] = c if v >= 1 else cv2.addWeighted(r, 1 - v, c, v, 0)
        q = min(1.0, tm / 0.6, max(0.0, (D - tm) / 0.6))
        yield cv2.convertScaleAbs(f, alpha=q) if q < 1 else f

def _encode(frames, crf, tmp):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "format=yuv420p", *_enc(crf), "-threads", "2", "-an", tmp], stdin=subprocess.PIPE)
    n = 0
    for f in frames: p.stdin.write(f.data); n += 1
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError(f"저장 실패: {tmp}")
    return n

def sample_shot(k, s):                      # 장면 가운데 0.5초만 만들어 용량을 가늠
    N = int(round(sum(DURS[i] for i in s["idx"]) * FPS)); tmp = f"{WD}/smp{k:02d}.mp4"
    n = _encode(shot_frames(k, s, N // 2, N // 2 + 15), 18, tmp); b = os.path.getsize(tmp); os.remove(tmp); return b / n * N

def pick_crf(ex, S, limit):                 # 전체가 파일 한도 안에 들면서 가장 선명한 화질값
    est = sum(ex.starmap(sample_shot, list(enumerate(S)), chunksize=1)); room = limit - TOTAL * 40_000 - 2_000_000
    return round(min(30, max(15.5, 18 + 6.3 * np.log2(est / (room * 0.88)))), 1)

def render_shot(k, s, crf):
    import hashlib
    key = hashlib.md5(json.dumps([s, [CARDS[i] for i in s["idx"]], [DURS[i] for i in s["idx"]], PARTS, BOOK, ORIG, CREDITS.get(s["bg"]), crf,
                                  os.path.getmtime(prep_bg(s["bg"]))], ensure_ascii=False).encode()).hexdigest()[:8]
    out, tmp = f"{WD}/fshot{k:02d}_{key}.mp4", f"{WD}/tmp{k:02d}.mp4"
    if not os.path.exists(out): _encode(shot_frames(k, s), crf, tmp); os.replace(tmp, out)      # 끝까지 만든 장면만 이 이름을 가짐
    return out

def make_music(path):
    sys.path.insert(0, "/home/claude")
    from make_review import music
    return music(path, TOTAL, MUSIC)

def final(out, limit=104_000_000):       # GitHub 한 파일 한도(100MiB) 아래
    vid, wav = f"{WD}/video.mp4", f"{WD}/m.wav"
    # 소리 깨짐 방지: 최고점 -2dB 이하로 맞춘 뒤 AAC 320k 48kHz. 영상은 장면마다 이미 최종 화질이라 다시 압축하지 않음.
    run(["ffmpeg", "-y", "-i", wav, "-af", "loudnorm=I=-20:TP=-2:LRA=11,aresample=48000", "-ar", "48000", f"{WD}/m2.wav"])
    run(["ffmpeg", "-y", "-i", vid, "-i", f"{WD}/m2.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out])
    assert os.path.getsize(out) <= limit, f"파일이 너무 큼: {os.path.getsize(out)}"
    return int(os.path.getsize(vid) * 8 / TOTAL / 1000)

if __name__ == "__main__":
    if "--frames" in sys.argv:
        for i, c in enumerate(CARDS):
            tp = f"{WD}/t{i+1:02d}.png"; text_png(c, tp); ch = f"{WD}/ch.png"; chrome_png(c[2], c[1], ch)
            b = Image.open(prep_bg(c[1])).resize((W, H)).convert("RGBA")
            Image.alpha_composite(Image.alpha_composite(b, Image.open(ch)), Image.open(tp)).convert("RGB").save(f"{WD}/prev{i+1:02d}.jpg", quality=80)
        print("cards", len(CARDS), "total", TOTAL); sys.exit()
    out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else f"/home/claude/review_v2_{EP:02d}.mp4"
    from multiprocessing import Pool
    S = shots(); _cv2(); [prep_bg(b) for b in dict.fromkeys(x["bg"] for x in S)]
    with Pool(2) as ex:
        crf = pick_crf(ex, S, 99_000_000); print("화질값", crf, "장면", len(S), flush=True)
        parts = ex.starmap(render_shot, [(k, s, crf) for k, s in enumerate(S)], chunksize=1)
    with open(f"{WD}/list.txt", "w") as f: f.writelines(f"file '{p}'\n" for p in parts)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{WD}/list.txt", "-c", "copy", f"{WD}/video.mp4"])
    title = make_music(f"{WD}/m.wav")
    vb = final(out)
    print(json.dumps({"out": out, "bytes": os.path.getsize(out), "total": TOTAL, "kbps": vb, "music": title}, ensure_ascii=False))

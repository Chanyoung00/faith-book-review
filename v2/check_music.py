"""오르골 찬송가 확인: 같은 음이 이어질 때 소리가 서로 지워지지 않는 씨앗값(seed) 찾기.
사용: python3 check_music.py <곡이름> <영상길이초> [찾을 시간(초)=60]      → 가장 좋은 씨앗값을 cards_NN.py 의 MUSIC["seed"] 에 넣는다
      python3 check_music.py <곡이름> <영상길이초> --wav <파일.wav>        → 실제 소리에서 음마다 들리는지 확인(0.4 아래가 없어야 함)"""
import sys, time, wave, numpy as np
sys.path.insert(0, "/home/claude"); import make_review as r

def plan(name, dur):
    h = r.HYMNS[name]; mel = h["mel"]; L = sum(d for _, d in mel); st = h.get("arp", 1)
    ks = [k for k in range(1, 12) if 48 <= (k * L + 4) * 60 / (dur - 3) <= 62]
    k = ks[0] if ks else max(1, round((dur - 3) * 55 / 60 / L)); spb = 60 / ((k * L + 4) * 60 / (dur - 3))
    B = np.cumsum([0] + [d for _, d in mel])[:-1]; M = np.array([m for m, _ in mel]); pts = [p for p, _ in h["ch"]] + [L]; arp = []
    for v in range(1, k, 2):
        for i, (p, c) in enumerate(h["ch"]):
            c = r.CH[c]; q = c[0] % 12
            for j, x in enumerate([48 + q, 55 + q, 60 + c[1] % 12]):
                if j * st < pts[i + 1] - p: arp.append((1.5 + (v * L + p + j * st) * spb, x, .35))
    base = np.concatenate([1.5 + (v * L + B) * spb for v in range(k)]); mid = np.tile(M, k)
    vel = np.concatenate([np.full(len(M), .9 if v % 2 == 0 else .75) for v in range(k)])
    return base, mid, vel, arp, (lambda m: 440 * 2 ** ((m + h["key"] - 12 - 69) / 12)), k, 60 / spb

def find(name, dur, secs):
    base, mid, vel, arp, hz, k, bpm = plan(name, dur); J = []
    for j in range(len(base)):
        P = [i for i in range(j) if mid[i] == mid[j] and base[j] - base[i] < 4.4]; Q = [a for a in arp if a[1] == mid[j] and -4.4 < a[0] - base[j] < .05]
        if P or Q: J.append((j, 2 * np.pi * hz(mid[j]), np.array(P, int), np.array(Q, float).reshape(-1, 3)))
    best, seed, s, t0 = 0, None, 1, time.time()
    while time.time() - t0 < secs:
        T = base + np.random.default_rng(s * 7919 + 7).normal(0, .006, len(base)); lo = 9
        for j, w, P, Q in J:
            t = T[j] + .11; own = vel[j] * np.exp(-.099); z = own * np.exp(-1j * w * T[j])
            if len(P): z += np.sum(vel[P] * np.exp(-.9 * (t - T[P])) * np.exp(-1j * w * T[P]))
            if len(Q): z += np.sum(Q[:, 2] * np.exp(-.9 * (t - Q[:, 0])) * np.exp(-1j * w * Q[:, 0]))
            lo = min(lo, abs(z) / own)
            if lo < best: break
        if lo > best: best, seed = lo, s
        s += 1
    print(f"절 {k}  빠르기 {bpm:.1f}  겹치는 음 {len(J)}개  →  씨앗값 {seed} (가장 약한 음 {best:.2f}, {s-1}개 살펴봄)")

def check(name, dur, path):
    base, mid, vel, _, hz, _, _ = plan(name, dur); w = wave.open(path); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels())[:, 0].astype(float); R = []
    for t, m, v in zip(base, mid, vel):
        i0, i1 = int((t + .02) * sr), int((t + .2) * sr); s = a[i0:i1] * np.hanning(i1 - i0); q = np.arange(len(s)) / sr
        R.append(abs(np.sum(s * np.exp(-2j * np.pi * hz(m) * q))) / len(s) / v)
    R = np.array(R) / np.median(R); print(f"음 {len(R)}개, 가장 약한 음 {R.min():.2f}, 0.4 아래 {(R < .4).sum()}개")

if __name__ == "__main__":
    if "--wav" in sys.argv: check(sys.argv[1], float(sys.argv[2]), sys.argv[sys.argv.index("--wav") + 1])
    else: find(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 60)

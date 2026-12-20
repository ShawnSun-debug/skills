"""伴奏去残留：用音高追踪识别「人声性质」成分并从伴奏中抑制。

核心思路：
  1. 对伴奏轨做 STFT
  2. 用人声频段（200-4000Hz）的谐波结构 + 平滑包络 判断哪些时频点是"人声性质"
     - 人声有明确基频与谐波列（f0, 2f0, 3f0...）
     - 混响尾巴/垫音则谐波结构弱、能量低但持续
  3. 对判定为人声的时频点做软掩码抑制（保留伴奏的鼓/贝斯/镲片）

这是后处理，不重训模型，效果立刻可见。
"""
import argparse
import subprocess

import numpy as np

FF = r"D:\分离\vocal-train\tools\ffmpeg.exe"
SR = 44100
N_FFT = 4096
HOP = 1024


def load(p, ac=2):
    q = subprocess.run([FF, "-v", "error", "-i", p, "-f", "f32le", "-acodec", "pcm_f32le",
                        "-ar", str(SR), "-ac", str(ac), "-"], capture_output=True)
    a = np.frombuffer(q.stdout, dtype=np.float32)
    return a.reshape(-1, ac) if ac == 2 else a


def save(p, x):
    x = np.clip(x, -1, 1).astype(np.float32)
    ac = 1 if x.ndim == 1 else x.shape[1]
    r = subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR),
                        "-ac", str(ac), "-i", "pipe:0", "-c:a", "pcm_s16le", p],
                       input=x.tobytes(), capture_output=True)
    return r.returncode == 0


def harmonic_score(mag, freqs, f0_min=80, f0_max=1000):
    """对每帧估计基频并计算谐波结构强度（0-1）。"""
    T = mag.shape[1]
    score = np.zeros(T, dtype=np.float64)
    harm_energy = np.zeros_like(mag, dtype=np.float64)

    for t in range(T):
        col = np.abs(mag[:, t]).astype(np.float64)
        total = col.sum() + 1e-12
        best_f0, best_val = 0.0, 0.0
        # 粗扫基频候选
        for f0 in np.arange(f0_min, f0_max, 4.0):
            k = np.arange(1, 9)
            idx = (f0 * k / (SR / N_FFT)).astype(int)
            idx = idx[(idx > 2) & (idx < len(col) - 1)]
            if len(idx) < 3:
                continue
            # 谐波处的能量（取邻域最大值，容忍微小偏移）
            h = np.array([col[max(0, i - 1):i + 2].max() for i in idx])
            if h.sum() <= 0:
                continue
            # 谐波强度 + 谐波间"空隙"程度（纯人声谐波之间能量低）
            peak_ratio = h.sum() / (total + 1e-12)
            flat = h.std() / (h.mean() + 1e-12)
            val = peak_ratio * (1.0 / (1.0 + flat))
            if val > best_val:
                best_val, best_f0 = val, f0
        score[t] = best_val
        if best_f0 > 0:
            k = np.arange(1, 9)
            idx = (best_f0 * k / (SR / N_FFT)).astype(int)
            idx = idx[(idx > 2) & (idx < len(col) - 1)]
            for i in idx:
                harm_energy[max(0, i - 1):i + 2, t] += col[i]
    return score, harm_energy


def suppress(acc, strength=1.0, f_lo=200, f_hi=5000, floor_db=-18.0):
    """对伴奏执行人声残留抑制。"""
    out = np.zeros_like(acc)
    win = np.hanning(N_FFT)
    for ch in range(acc.shape[1]):
        x = acc[:, ch]
        n = 1 + (len(x) - N_FFT) // HOP
        if n < 4:
            out[:, ch] = x
            continue
        S = np.zeros((N_FFT // 2 + 1, n), np.complex128)
        mag = np.zeros_like(S)
        for i in range(n):
            s = i * HOP
            seg = x[s:s + N_FFT] * win
            spec = np.fft.rfft(seg)
            S[:, i] = spec
            mag[:, i] = np.abs(spec)
        freqs = np.fft.rfftfreq(N_FFT, 1 / SR)

        score, _ = harmonic_score(mag, freqs)
        # 平滑，避免帧间抖动
        k = np.ones(5) / 5.0
        sm = np.convolve(score, k, mode="same")
        # 归一化到 0-1
        hi = np.percentile(sm, 92) + 1e-12
        sm = np.clip(sm / hi, 0, 1)

        # 频带掩码：人声频段内才抑制
        band = ((freqs >= f_lo) & (freqs <= f_hi)).astype(np.float64)[:, None]
        # 增益：人声性质越强，压得越深
        min_gain = 10 ** (floor_db / 20.0)
        gain = 1.0 - strength * sm[None, :] * band * (1.0 - min_gain)
        gain = np.clip(gain, min_gain, 1.0)
        # 对极低频（鼓/贝斯）不抑制
        low = (freqs < 150).astype(np.float64)[:, None]
        gain = gain * (1 - low) + low

        # 重建
        y = np.zeros(len(x) + N_FFT)
        wsum = np.zeros(len(x) + N_FFT)
        for i in range(n):
            s = i * HOP
            y[s:s + N_FFT] += np.fft.irfft(S[:, i] * gain[:, i], n=N_FFT) * win
            wsum[s:s + N_FFT] += win ** 2
        y = y[:len(x)] / np.maximum(wsum[:len(x)], 1e-8)
        out[:, ch] = y
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--acc", required=True, help="伴奏 wav")
    ap.add_argument("--out", required=True, help="输出 wav")
    ap.add_argument("--strength", type=float, default=0.85)
    ap.add_argument("--floor-db", type=float, default=-20.0)
    a = ap.parse_args()

    acc = load(a.acc, 2)
    print("伴奏 %.1fs" % (len(acc) / SR))
    res = suppress(acc, a.strength, floor_db=a.floor_db)
    save(a.out, res)

    def band_r(x, lo, hi):
        X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
        fr = np.fft.rfftfreq(len(x), 1 / SR)
        m = (fr >= lo) & (fr <= hi)
        return float(X[m].sum() / (X.sum() + 1e-12))

    m0 = acc.mean(axis=1)
    m1 = res.mean(axis=1)
    print("人声频段占比: %.2f%% -> %.2f%%" % (
        100 * band_r(m0, 200, 4000), 100 * band_r(m1, 200, 4000)))
    print("低频占比:     %.2f%% -> %.2f%%" % (
        100 * band_r(m0, 20, 120), 100 * band_r(m1, 20, 120)))
    print("已写 %s" % a.out)


if __name__ == "__main__":
    main()

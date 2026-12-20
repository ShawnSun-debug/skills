"""诊断伴奏轨的人声残留：定位残留频段、能量与时间分布。

判据思路：
  人声主要能量在 200Hz-4kHz，且随演唱起伏；伴奏的鼓/贝斯在低频、
  镲片在 >6kHz。若伴奏轨在 200-4kHz 有明显能量且随时间起伏（而非恒定），
  就是人声残留。
"""
import argparse
import subprocess
import sys

import numpy as np

FF = r"D:\分离\vocal-train\tools\ffmpeg.exe"
SR = 44100


def load(p, ac=2):
    q = subprocess.run([FF, "-v", "error", "-i", p, "-f", "f32le", "-acodec", "pcm_f32le",
                        "-ar", str(SR), "-ac", str(ac), "-"], capture_output=True)
    a = np.frombuffer(q.stdout, dtype=np.float32)
    return a.reshape(-1, ac) if ac == 2 else a


def band_energy(x, lo, hi):
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    m = (fr >= lo) & (fr <= hi)
    return float(X[m].sum())


def diagnose(acc_path, voc_path=None, label=""):
    acc = load(acc_path, 1)
    n = len(acc)
    print("\n=== %s ===" % label)
    print("伴奏轨长度 %.1fs" % (n / SR))

    bands = [(20, 120, "低频(鼓/贝斯)"), (200, 400, "人声基频区"),
             (400, 1200, "人声主体"), (1200, 4000, "人声齿音/泛音"),
             (6000, 16000, "高频(镲片)")]
    tot = band_energy(acc, 20, 20000) + 1e-12
    for lo, hi, name in bands:
        e = band_energy(acc, lo, hi)
        print("  %-16s %5.1f-%-6.0fHz  占比 %6.2f%%  %6.1f dB" % (
            name, lo, hi, 100 * e / tot, 10 * np.log10(e / tot + 1e-12)))

    # 200-4000Hz 随时间起伏：人声残留会起伏，纯伴奏相对平稳
    win = SR * 2
    vals = []
    for i in range(0, n - win, win):
        seg = acc[i:i + win]
        vals.append(band_energy(seg, 200, 4000))
    vals = np.array(vals)
    if len(vals) > 2:
        vals = vals / (vals.mean() + 1e-12)
        print("  人声频段随时间起伏: 标准差 %.3f（>0.5 说明有明显人声残留）"
              % float(vals.std()))

    # 与人声轨的相关性（若有）
    if voc_path:
        v = load(voc_path, 1)
        m = min(len(acc), len(v))
        c = float(np.corrcoef(acc[:m], v[:m])[0, 1])
        ea = np.mean(acc[:m] ** 2)
        ev = np.mean(v[:m] ** 2)
        print("  伴奏与人声相关 %.4f（高=人声漏进了伴奏）" % c)
        print("  伴奏/人声 能量比 %.4f (%.1f dB)" % (
            ea / (ev + 1e-12), 10 * np.log10(ea / (ev + 1e-12) + 1e-12)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description="诊断伴奏轨里的人声残留：频段占比、随时间起伏、与人声轨相关性",
        epilog="判读：人声频段(200-4000Hz)占比高 + 起伏>0.5 即为真人声残留。")
    ap.add_argument("acc", help="伴奏 wav")
    ap.add_argument("voc", nargs="?", default=None, help="人声 wav（可选，用于算相关性）")
    ap.add_argument("label", nargs="?", default="诊断", help="报告标题")
    a = ap.parse_args()
    diagnose(a.acc, a.voc, a.label)

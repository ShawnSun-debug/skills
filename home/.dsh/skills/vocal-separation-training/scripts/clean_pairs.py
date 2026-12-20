"""清洗配对数据：剔除人声能量异常（>1.2）或过小（<1e-4）的片段。

人声比 = 人声能量 / 混音能量，物理上应 < 1（人声是混音的一部分）。
>1.2 说明相减增益估反了；<1e-4 说明基本没分离出人声。
"""
import argparse
import glob
import os
import shutil
import subprocess

import numpy as np

FF = r"D:\分离\vocal-train\tools\ffmpeg.exe"
BASE = r"D:\分离\vocal-train\data"


def ratio(d):
    m = os.path.join(d, "mixture.wav")
    v = os.path.join(d, "vocals.wav")
    if not (os.path.exists(m) and os.path.exists(v)):
        return None
    def ld(p):
        q = subprocess.run([FF, "-v", "error", "-i", p, "-f", "f32le", "-acodec",
                            "pcm_f32le", "-ar", "44100", "-ac", "2", "-"],
                           capture_output=True)
        return np.frombuffer(q.stdout, dtype=np.float32)
    a, b = ld(m), ld(v)
    if len(a) == 0 or len(b) == 0:
        return None
    n = min(len(a), len(b))
    em = float(np.mean(a[:n] ** 2))
    ev = float(np.mean(b[:n] ** 2))
    return ev / (em + 1e-12)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dirs", nargs="+",
                    default=[os.path.join(BASE, "pairs_real"),
                             os.path.join(BASE, "pairs_inst")])
    ap.add_argument("--hi", type=float, default=1.2)
    ap.add_argument("--lo", type=float, default=1e-4)
    ap.add_argument("--apply", action="store_true", help="真的删除（默认只报告）")
    a = ap.parse_args()

    total_bad = 0
    for d0 in a.dirs:
        ds = [d for d in glob.glob(os.path.join(d0, "*")) if os.path.isdir(d)]
        bad = []
        for d in ds:
            r = ratio(d)
            if r is None:
                bad.append((d, -1.0, "读不出"))
                continue
            if r > a.hi or r < a.lo:
                bad.append((d, r, "偏高" if r > a.hi else "过低"))
        print("%-52s 共 %d，异常 %d" % (os.path.basename(d0), len(ds), len(bad)))
        for d, r, why in bad[:12]:
            print("   %-22s ratio=%.4f  %s" % (os.path.basename(d), r, why))
        if len(bad) > 12:
            print("   ... 还有 %d 个" % (len(bad) - 12))
        if a.apply:
            for d, r, why in bad:
                shutil.rmtree(d, ignore_errors=True)
            print("   已删除 %d 个异常片段" % len(bad))
        total_bad += len(bad)
    print("\n合计异常 %d 个" % total_bad)
    if not a.apply:
        print("（这是 dry-run，加 --apply 才会真删）")


if __name__ == "__main__":
    main()

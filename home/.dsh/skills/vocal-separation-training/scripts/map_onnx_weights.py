#!/usr/bin/env python
"""把 MDX 结构的 ONNX 权重映射进官方 ConvTDFNet，并自证正确性。

# 干什么：ONNX -> PyTorch 权重映射（按前向图序），输出可训练 pth，并用
#         ONNXRuntime 对拍验证。专治 4 类静默错误见 docs/script-card-c1.md。
# 谁触发：换新基线模型时人工调用；训练前检查。
# 输入：  --onnx --official --out 必填；--tol / --check / --json 选填
# 输出：  stdout 打印统计与对拍结果；成功写平铺 state_dict
# 副作用：覆盖 --out；幂等
# 失败时：1 = 映射或对拍不合格；2 = 参数/环境错误
# 验收：  see docs/acceptance.md#c1-权重映射

用法:
  python scripts/map_onnx_weights.py --onnx models/base.onnx \
      --official official --out models/init.pth
"""
import argparse
import importlib.util
import json
import os
import sys


def die(msg, code=2):
    print("[map] 错误: " + msg, file=sys.stderr)
    sys.exit(code)


def load_official(official_dir):
    """加载官方 mdxnet.py，绕开其包的 __init__（会 import wandb 等重依赖）。"""
    mod_path = os.path.join(official_dir, "src", "models", "mdxnet.py")
    if not os.path.exists(mod_path):
        die("找不到官方模型代码: %s（--official 应指向含 src/models/mdxnet.py 的目录）"
            % mod_path)

    # lightning 2.x 移除了 1.x 的类型名，官方代码在注解里引用它
    try:
        import pytorch_lightning as pl
        import pytorch_lightning.loggers as pll
        if not hasattr(pll, "LightningLoggerBase"):
            class _L:  # noqa
                pass
            pll.LightningLoggerBase = _L
        pl.LightningLoggerBase = pll.LightningLoggerBase
        if not hasattr(pl.LightningModule, "_map_noop_patched"):
            pl.LightningModule.load_from_checkpoint = classmethod(lambda cls, *a, **k: None)
            pl.LightningModule._map_noop_patched = True
    except Exception:
        pass

    # torch 2.x 要求 stft 显式 return_complex，官方按 1.x 的实数栈写
    import torch
    if not getattr(torch, "_map_stft_patched", False):
        _orig = torch.stft

        def _stft(*a, **k):
            k.setdefault("return_complex", False)
            return _orig(*a, **k)

        torch.stft = _stft
        torch._map_stft_patched = True

    sys.path.insert(0, official_dir)
    spec = importlib.util.spec_from_file_location("mdxnet_official", mod_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "ConvTDFNet"):
        die("官方代码里没有 ConvTDFNet 类")
    return mod


def build_model(mod, dim_c=4, dim_f=2048, dim_t=512, n_fft=4096, hop=1024,
                num_blocks=10, l=3, g=32, k=3, bn=8):
    return mod.ConvTDFNet(
        target_name="vocals", lr=1e-4, optimizer="adam",
        dim_c=dim_c, dim_f=dim_f, dim_t=dim_t, n_fft=n_fft, hop_length=hop,
        num_blocks=num_blocks, l=l, g=g, k=k, bn=bn, bias=False,
        overlap=0.25, ckpt=None)


def infer_arch(graph):
    """从 ONNX 反推架构参数，避免硬编码错配。"""
    import numpy as np
    from onnx import numpy_helper
    inits = {t.name: numpy_helper.to_array(t) for t in graph.initializer}
    convs = []
    for node in graph.node:
        if node.op_type in ("Conv", "ConvTranspose"):
            w = node.input[1]
            if w in inits and inits[w].ndim == 4:
                convs.append(inits[w].shape[0])
    # ONNX 的 Conv 输出通道 = 该层 out；g 取首层输出
    g = convs[0] if convs else 32
    return {"g": int(g)}


def map_weights(model, graph):
    """核心：严格按前向图序配对卷积与全连接。返回 (state_dict_patch, stats)。"""
    import numpy as np
    import torch
    import torch.nn as nn
    from onnx import numpy_helper

    sd = model.state_dict()
    inits = {t.name: numpy_helper.to_array(t) for t in graph.initializer}

    # ---- 1) ONNX 侧：按节点出现顺序收集带权重的算子 ----
    conv_seq = []
    for node in graph.node:
        if node.op_type not in ("Conv", "ConvTranspose"):
            continue
        w = node.input[1]
        b = node.input[2] if len(node.input) > 2 and node.input[2] in inits else None
        conv_seq.append((node.op_type, w, b))

    # ---- 2) PyTorch 侧：按官方 forward 顺序排出卷积槽位 ----
    n = len(model.encoding_blocks)
    h = len(model.encoding_blocks[0].tfc.H)
    order = ["first_conv.0"]
    for i in range(n):
        for j in range(h):
            order.append("encoding_blocks.%d.tfc.H.%d.0" % (i, j))
        if hasattr(model, "ds") and i < len(model.ds):
            order.append("ds.%d.0" % i)
    for j in range(len(model.bottleneck_block.tfc.H)):
        order.append("bottleneck_block.tfc.H.%d.0" % j)
    for i in range(n):
        if hasattr(model, "us") and i < len(model.us):
            order.append("us.%d.0" % i)
        for j in range(h):
            order.append("decoding_blocks.%d.tfc.H.%d.0" % (i, j))
    order.append("final_conv.0")

    # 只保留真实存在于 state_dict 的槽位
    conv_slots = [k + ".weight" for k in order if (k + ".weight") in sd]
    if len(conv_slots) != len(conv_seq):
        print("[map] 警告: ONNX 卷积 %d 个，PyTorch 槽位 %d 个，按较短者配对"
              % (len(conv_seq), len(conv_slots)))

    out = {}
    paired = 0
    mismatched = []
    for slot, (op, ow, ob) in zip(conv_slots, conv_seq):
        W = inits[ow]
        want = tuple(sd[slot].shape)
        had = tuple(W.shape)
        if want == had:
            arr = W
        elif want == (had[1], had[0]) + had[2:]:
            arr = W.transpose(1, 0, 2, 3)
        else:
            mismatched.append((slot, want, had))
            continue
        out[slot] = torch.from_numpy(np.ascontiguousarray(arr)).clone().to(torch.float32)
        bias_key = slot[:-len("weight")] + "bias"
        if bias_key in sd:
            if ob is not None and tuple(sd[bias_key].shape) == tuple(inits[ob].shape):
                out[bias_key] = torch.from_numpy(
                    np.ascontiguousarray(inits[ob])).clone().to(torch.float32)
            else:
                out[bias_key] = torch.zeros_like(sd[bias_key])
        paired += 1

    # ---- 3) 线性层：按图序，不按名字排序 ----
    mm = []
    for node in graph.node:
        if node.op_type in ("MatMul", "Gemm"):
            for i in node.input[1:]:
                if i in inits and inits[i].ndim == 2:
                    mm.append(i)
                    break
    lin_order = []
    for base in (["encoding_blocks.%d.tdf" % i for i in range(n)]
                 + ["bottleneck_block.tdf"]
                 + ["decoding_blocks.%d.tdf" % i for i in range(n)]):
        for sub in ("0", "3"):
            k = "%s.%s.weight" % (base, sub)
            if k in sd:
                lin_order.append(k)
    lin_paired = 0
    for slot, nm in zip(lin_order, mm):
        a = inits[nm]
        if tuple(sd[slot].shape) == tuple(a.shape):
            out[slot] = torch.from_numpy(np.ascontiguousarray(a)).clone().to(torch.float32)
            lin_paired += 1
        elif tuple(sd[slot].shape) == tuple(a.shape[::-1]):
            out[slot] = torch.from_numpy(np.ascontiguousarray(a.T)).clone().to(torch.float32)
            lin_paired += 1

    # ---- 4) 语义名兜底（BN 统计量等）----
    import re
    def sem(nm):
        for src, dst in (("ds_dense", "encoding_blocks"), ("us_dense", "decoding_blocks")):
            m = re.match(r"^%s\.(\d+)\.tdf\.(\d+)\.(.+)$" % src, nm)
            if m:
                return "%s.%s.tdf.%s.%s" % (dst, m.group(1), m.group(2), m.group(3))
        m = re.match(r"^mid_dense\.tdf\.(\d+)\.(.+)$", nm)
        return "bottleneck_block.tdf.%s.%s" % (m.group(1), m.group(2)) if m else nm

    sem_paired = 0
    for nm, a in inits.items():
        if nm.isdigit():
            continue
        p = sem(nm)
        if p in sd and p not in out and tuple(sd[p].shape) == tuple(a.shape):
            out[p] = torch.from_numpy(np.ascontiguousarray(a)).clone().to(torch.float32)
            sem_paired += 1

    # ---- 5) 剩余 1D：BN 恒等（ONNX 折叠后 BN 统计量无意义）----
    for k in sd:
        if k in out:
            continue
        if k.endswith("running_mean") or k.endswith("num_batches_tracked"):
            out[k] = torch.zeros_like(sd[k])
        elif k.endswith("running_var"):
            out[k] = torch.ones_like(sd[k]) * (1.0 - 1e-5)
        elif k.endswith(".weight"):
            out[k] = torch.ones_like(sd[k])
        elif k.endswith(".bias"):
            out[k] = torch.zeros_like(sd[k])

    final = dict(sd)
    final.update(out)
    stats = {"conv_paired": paired, "conv_onnx": len(conv_seq),
             "lin_paired": lin_paired, "lin_targets": len(lin_order),
             "sem_paired": sem_paired, "mismatched": mismatched}
    return final, stats


def check_folded(graph):
    """检测 BN 是否已折叠进卷积（第 1 类静默错误的前提判断）。"""
    from onnx import numpy_helper
    inits = {t.name for t in graph.initializer}
    produced = {}
    for node in graph.node:
        for o in node.output:
            produced.setdefault(o, []).append(node)
    n_conv = n_bias = n_bn_after = 0
    for node in graph.node:
        if node.op_type != "Conv":
            continue
        n_conv += 1
        if len(node.input) > 2 and node.input[2] in inits:
            n_bias += 1
        nxt = produced.get(node.output[0], [])
        if nxt and nxt[0].op_type == "BatchNormalization":
            n_bn_after += 1
    return {"conv": n_conv, "with_bias": n_bias, "followed_by_bn": n_bn_after,
            "folded": n_conv > 0 and n_bn_after == 0}


def run_parity(model, onnx_path, tol):
    """数值对拍：PyTorch(已灌权重) vs ONNXRuntime，同输入同输出。"""
    import numpy as np
    import onnxruntime as ort
    import torch

    sess = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])
    iname = sess.get_inputs()[0].name
    shape = [d if isinstance(d, int) and d > 0 else 1 for d in sess.get_inputs()[0].shape]
    # 固定随机种子，保证可复现
    g = torch.Generator().manual_seed(1234)
    x = torch.randn(*shape, generator=g)
    with torch.no_grad():
        ref = model(x).cpu().numpy()
    got = sess.run(None, {iname: x.numpy()})[0]

    if not np.isfinite(ref).all():
        n_nan = int(np.isnan(ref).sum())
        return {"ok": False, "reason": "PyTorch 输出含非有限值（NaN/Inf %d 个）" % n_nan}
    if not np.isfinite(got).all():
        return {"ok": False, "reason": "ONNX 输出含非有限值"}
    diff = float(np.abs(ref - got).max())
    corr = float(np.corrcoef(ref.ravel(), got.ravel())[0, 1])
    scale = float(np.abs(got).max()) + 1e-12
    ok = (diff <= tol) and (corr > 0.9999)
    return {"ok": ok, "maxdiff": diff, "corr": corr,
            "rel": diff / scale, "input_shape": shape,
            "ref_range": [float(ref.min()), float(ref.max())],
            "got_range": [float(got.min()), float(got.max())]}


def main():
    ap = argparse.ArgumentParser(
        description="ONNX 权重 -> 官方 ConvTDFNet 可训练 pth，并自证正确性",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="验收：corr>0.9999 且 maxdiff<1e-3，退出码 0。")
    ap.add_argument("--onnx", required=True, help="基线 ONNX 路径")
    ap.add_argument("--official", required=True, help="官方 mdx-net 目录（含 src/models/mdxnet.py）")
    ap.add_argument("--out", required=True, help="输出 pth 路径（平铺 state_dict）")
    ap.add_argument("--tol", type=float, default=1e-3, help="对拍容差，默认 1e-3")
    ap.add_argument("--check", action="store_true", help="只检查不写盘")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出结果")
    a = ap.parse_args()

    if not os.path.exists(a.onnx):
        die("ONNX 不存在: %s" % a.onnx)

    import onnx
    import torch

    graph = onnx.load(a.onnx).graph
    folded = check_folded(graph)
    print("[map] ONNX: %s" % os.path.basename(a.onnx))
    print("[map] Conv %d 个，带 bias %d 个，后接 BN %d 个 -> %s"
          % (folded["conv"], folded["with_bias"], folded["followed_by_bn"],
             "BN 已折叠（BN 必须恒等）" if folded["folded"] else "BN 未折叠"))

    mod = load_official(a.official)
    arch = infer_arch(graph)
    model = build_model(mod, g=arch["g"])
    print("[map] 模型参数 %.3fM，state_dict %d 个键"
          % (sum(v.numel() for v in model.state_dict().values()) / 1e6,
             len(model.state_dict())))

    final, stats = map_weights(model, graph)
    print("[map] 卷积配对 %d/%d，线性 %d/%d，语义名兜底 %d"
          % (stats["conv_paired"], stats["conv_onnx"],
             stats["lin_paired"], stats["lin_targets"], stats["sem_paired"]))
    for slot, want, had in stats["mismatched"][:5]:
        print("[map]   形状不符 %s: 期望 %s / 实际 %s" % (slot, want, had), file=sys.stderr)

    model.load_state_dict(final, strict=False)
    model.eval()

    par = run_parity(model, a.onnx, a.tol)
    if a.json:
        print(json.dumps({"folded": folded, "stats": {k: v for k, v in stats.items()
                                                      if k != "mismatched"},
                          "parity": par}, ensure_ascii=False, indent=1))
    else:
        if "corr" in par:
            print("[map] 对拍: corr=%.6f  maxdiff=%.3e  相对误差=%.2e"
                  % (par["corr"], par["maxdiff"], par["rel"]))
        print("[map] 结论: %s" % ("通过" if par["ok"] else "不通过 - " + par.get("reason", "")))

    if not par["ok"]:
        die(par.get("reason") or
            "数值对拍不达标（corr=%.6f, maxdiff=%.3e），映射可能有误"
            % (par.get("corr", 0), par.get("maxdiff", 0)), code=1)

    if a.check:
        print("[map] --check 模式，不写盘")
        return

    # 强制平铺写出：绝对不能包 {"model": ...}，否则 finetune 会静默不加载
    torch.save(final, a.out)
    rt = torch.load(a.out, map_location="cpu", weights_only=False)
    if isinstance(rt, dict) and "state_dict" not in rt and "model" not in rt:
        top = list(rt.keys())[:3]
        if all(isinstance(rt[k], (dict,)) for k in top) and len(rt) <= 2:
            die("写出格式异常（疑似被包裹）: %s" % top)
    print("[map] 已写 %s（平铺 state_dict，%d 个键）" % (a.out, len(rt)))


if __name__ == "__main__":
    main()

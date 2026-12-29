# -*- coding: utf-8 -*-
"""mutate.py — 6 处变异：改坏引擎后 verify 必须变红（临时副本，不动交付树）
用法: python tools/mutate.py
"""
import os, sys, json, shutil, tempfile, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MUT = [
    ("M01", "reference/app.js",
     'return state.cat === "__all__" || d.cat === state.cat;',
     'return true;',
     "品类筛选失效 -> V12 必红"),
    ("M02", "reference/app.js",
     "if (state.sort === \"price_asc\") { arr.sort(function (a, b) { return a.price_fen - b.price_fen; }); }",
     "if (state.sort === \"price_asc\") { arr.sort(function (a, b) { return b.price_fen - a.price_fen; }); }",
     "升序变降序 -> V13 必红"),
    ("M03", "reference/app.js",
     "if (!d.on_sale) { btn.disabled = true; }",
     "if (!d.on_sale) { }",
     "已停售不禁点 -> V15 必红"),
    ("M04", "reference/app.js",
     "state.cart[code] = (state.cart[code] || 0) + 1;",
     "state.cart[code] = 1;",
     "加询价不累加 -> V17 必红"),
    ("M05", "reference/app.js",
     "state.seq += 1;",
     "state.seq = 1;",
     "回执号恒为 0001 -> V19 必红"),
    ("M06", "reference/app.js",
     "if (!/^1\\d{10}$/.test(m)) { errs.push(\"请填写 11 位手机号\"); }",
     "if (!/^1\\d+$/.test(m)) { errs.push(\"请填写 11 位手机号\"); }",
     "手机号位数校验被放宽 -> V18 必红"),
]


def run_verify(dst):
    r = subprocess.run([sys.executable, os.path.join(dst, "tools", "verify.py")], cwd=dst,
                       capture_output=True, text=True, encoding="utf-8", timeout=600)
    return r.returncode, r.stdout


def main():
    caught = missed = invalid = 0
    for mid, rel, old, new, desc in MUT:
        tmp = tempfile.mkdtemp(prefix="b1_mut_")
        dst = os.path.join(tmp, "pkg")
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "dist", "*.zip", "_*"))
        p = os.path.join(dst, rel)
        src = open(p, encoding="utf-8").read()
        if old not in src:
            invalid += 1
            print("[INVALID] %s 锚点没命中: %s" % (mid, rel), flush=True)
            continue
        src = src.replace(old, new, 1)
        open(p, "w", encoding="utf-8", newline="\n").write(src)
        rc, out = run_verify(dst)
        fails = [l for l in out.splitlines() if l.startswith("[FAIL]")]
        if rc != 0 and fails:
            caught += 1
            print("[CAUGHT ] %s %s | %s | %d 条 FAIL: %s" % (mid, desc, rel, len(fails), fails[0][:120]), flush=True)
        else:
            missed += 1
            print("[MISSED ] %s %s | rc=%s" % (mid, desc, rc), flush=True)
    print("MUTATION 抓到 %d/%d（每条 [CAUGHT] = 故意改坏后 verify 正确地变红；看的是 MISSED 与 INVALID 是否为 0）" % (caught, len(MUT)), flush=True)
    print("CAUGHT %d / MISSED %d / INVALID %d" % (caught, missed, invalid), flush=True)
    return 0 if (caught == len(MUT) and invalid == 0) else 1


if __name__ == "__main__":
    sys.exit(main())

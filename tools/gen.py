# -*- coding: utf-8 -*-
"""gen.py — 从 spec.json 生成 data.json（幂等）"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    sp = json.load(open(os.path.join(ROOT, "spec.json"), encoding="utf-8"))
    out = []
    for i, p in enumerate(sp["products"]):
        cat, name, spec_, price, off = p
        out.append({"code": sp["prefix"] + str(101 + i), "name": name, "cat": cat,
                    "spec": spec_, "price_fen": price, "on_sale": (not off)})
    with open(os.path.join(ROOT, "data.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("gen: data.json rows=%d" % len(out))


if __name__ == "__main__":
    main()

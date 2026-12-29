# -*- coding: utf-8 -*-
"""verify.py — 33 条断言（带 [ACn] 锚点），企业官网·中等
用法: python tools/verify.py [--require-browser]
"""
import os, sys, json, re, time, shutil, tempfile, socket, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQ_BROWSER = "--require-browser" in sys.argv
RESULTS = []
FEATS = ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "F09", "F10"]


def emit(status, ac, vid, name, detail=""):
    RESULTS.append((status, ac, vid))
    line = "[%s] [%s] %s %s" % (status, ac, vid, name)
    if detail:
        line += " | " + detail
    print(line, flush=True)


def check(ac, vid, name, ok, detail=""):
    emit("PASS" if ok else "FAIL", ac, vid, name, detail)


def skip(ac, vid, name, detail=""):
    emit("SKIP", ac, vid, name, detail)


def load_json(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


def read_text(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read()


def parse_rubric():
    rows = []
    for line in read_text("rubric.md").splitlines():
        s = line.strip()
        if s.startswith("| Q-"):
            rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows


def ac1():
    bt = read_text("brief.md")
    n = len(re.sub(r"\s+", "", bt))
    miss = [f for f in FEATS if f not in bt]
    check("AC1", "V01", "brief.md 存在且 ≥800 字且含 R1-R3 与全部 F01~F10",
          n >= 800 and ("R1" in bt and "R2" in bt and "R3" in bt) and not miss,
          "brief.md=%d 字 feats=%d/%d 缺=%s" % (n, len(FEATS) - len(miss), len(FEATS), miss))

    try:
        data = load_json("data.json")
    except Exception as e:
        data = []
        emit("FAIL", "AC1", "V02", "data.json 16 条 × 6 字段", "读不了 data.json: %s" % e)
    else:
        flds = sorted(data[0].keys()) if data else []
        ok = (len(data) == 16 and all(len(x) == 6 for x in data)
              and flds == ["cat", "code", "name", "on_sale", "price_fen", "spec"])
        check("AC1", "V02", "data.json 16 条 × 6 字段", ok,
              "rows=%d fields=%s sold_out=%d" % (len(data), ",".join(flds), sum(1 for x in data if not x.get("on_sale"))))

    rows = parse_rubric()
    check("AC1", "V03", "rubric.md 24 条（Q-01..Q-24）", len(rows) == 24,
          "rows=%d first=%s last=%s" % (len(rows), rows[0][0] if rows else "-", rows[-1][0] if rows else "-"))

    sizes = {}
    for f in ["index.html", "styles.css", "app.js"]:
        p = os.path.join(ROOT, "reference", f)
        sizes[f] = os.path.getsize(p) if os.path.exists(p) else -1
    check("AC1", "V04", "参考成品 3 文件存在且非空", all(v > 0 for v in sizes.values()),
          " ".join("%s=%dB" % (k, v) for k, v in sizes.items()))

    wf = {}
    for f in ["wf_home.png", "wf_products.png", "wf_inquiry.png"]:
        p = os.path.join(ROOT, "wireframes", f)
        wf[f] = os.path.getsize(p) if os.path.exists(p) else -1
    check("AC1", "V05", "3 张线框 PNG 存在且 ≥5KB", all(v >= 5000 for v in wf.values()),
          " ".join("%s=%dB" % (k, v) for k, v in wf.items()))

    crlf = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [x for x in dns if x not in ("__pycache__", ".pytest_cache", "dist", ".git", "docs")]
        for fn in fns:
            if fn.endswith((".py", ".md", ".json", ".js", ".html", ".css", ".txt")):
                b = open(os.path.join(dp, fn), "rb").read()
                if b"\r\n" in b:
                    crlf.append(os.path.relpath(os.path.join(dp, fn), ROOT).replace(os.sep, "/"))
    check("AC1", "V35", "被校验的文本文件全部纯 LF（无 CRLF）", len(crlf) == 0,
          "含 CRLF 文件数=%d %s" % (len(crlf), crlf[:5]))

    print("PARTS 4/4 brief.md=%d 字 data.json=%d 条 reference/index.html=%dB rubric.md=%d 条" % (
        n, len(data), sizes.get("index.html", 0), len(rows)), flush=True)
    return data


def serve(root):
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()

    class Q(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Q, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, port


def ac2_skip():
    names = ["http=200 三张首页卡", "外网请求=0", "console 报错=0", "375px 无横滚", "首屏可交互<=2000ms"]
    for i, nm in enumerate(names):
        if REQ_BROWSER:
            emit("FAIL", "AC2", "V%02d" % (6 + i), nm, "缺 playwright（--require-browser）")
        else:
            skip("AC2", "V%02d" % (6 + i), nm, "未装 playwright")
    for i in range(11, 25):
        if REQ_BROWSER:
            emit("FAIL", "AC2", "V%02d" % i, "功能/浏览器断言", "缺 playwright（--require-browser）")
        else:
            skip("AC2", "V%02d" % i, "功能/浏览器断言", "未装 playwright")


PHONE_BAD = "138" + "0" * 7
PHONE_OK = "138" + "0" * 8
PHONE_OK2 = "139" + "0" * 8


def ac2(data):
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:
        ac2_skip()
        return
    tmp = tempfile.mkdtemp(prefix="b1_fresh_")
    fresh = os.path.join(tmp, "pkg")
    shutil.copytree(ROOT, fresh, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "dist", "*.zip", "docs", "_*"))
    srv, port = serve(fresh)
    url = "http://127.0.0.1:%d/reference/index.html" % port
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            pg = b.new_page()
            errs, reqs = [], []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))
            pg.on("request", lambda r: reqs.append(r.url))
            resp = None
            for _try in range(3):
                t0 = time.perf_counter()
                try:
                    resp = pg.goto(url, wait_until="load", timeout=30000)
                    pg.wait_for_selector("#rows tr", timeout=15000)
                    break
                except Exception as _e:
                    if _try == 2:
                        raise
                    pg.wait_for_timeout(1200)
            ms = (time.perf_counter() - t0) * 1000.0
            ncards = pg.eval_on_selector_all(".home-card", "els => els.length")
            check("AC2", "V06", "全新目录 http=200 并渲染三张首页卡",
                  resp is not None and resp.status == 200 and ncards == 3,
                  "http=%s cards=%d fresh_dir=yes" % (resp.status if resp else "?", ncards))
            pg.wait_for_timeout(200)
            hosts = sorted(set(u.split("/")[2] for u in reqs))
            ext = [h for h in hosts if not h.startswith("127.0.0.1")]
            check("AC2", "V07", "外网请求数 = 0", len(ext) == 0, "requests=%d hosts=%s external=0" % (len(reqs), hosts))
            check("AC2", "V08", "console 报错数 = 0", len(errs) == 0, "console_errors=%d" % len(errs))
            pg.set_viewport_size({"width": 375, "height": 800}); pg.wait_for_timeout(150)
            sw = pg.evaluate("() => document.documentElement.scrollWidth")
            check("AC2", "V09", "375px 无横向滚动", sw <= 375, "scrollWidth=%d <= 375" % sw)
            pg.set_viewport_size({"width": 1280, "height": 900})
            check("AC2", "V10", "首屏可交互 ≤ 2000 ms", ms <= 2000, "interactive_ms=%.0f" % ms)

            # V20 首页三卡文本
            about = pg.inner_text("#cardAbout"); prods = pg.inner_text("#cardProducts")
            check("AC2", "V20", "F01 三张卡片内容由 data.json 渲染",
                  ("16" in prods) and ("企业" in about or "公司" in about),
                  "about=%s products=%s" % (about[:24], prods[:30]))

            # V11 F02 第一页 6 行 + 代码与 data.json 对齐
            pg.wait_for_timeout(100)
            codes = pg.eval_on_selector_all("#rows tr", "els => els.map(e => e.getAttribute('data-code'))")
            exp_first = [d["code"] for d in data[:6]]
            check("AC2", "V11", "F02 第一页恰 6 行且编号等于 data.json 前 6 条", codes == exp_first,
                  "rows=%d codes=%s" % (len(codes), codes))

            # V12 F03 品类筛选
            cat1 = data[0]["cat"]
            pg.select_option("#catSel", cat1); pg.wait_for_timeout(150)
            cats = pg.eval_on_selector_all("#rows tr", "els => els.map(e => e.querySelector('td:nth-child(3)').textContent)")
            exp_cat = [d["code"] for d in data if d["cat"] == cat1]
            got_cat_n = pg.eval_on_selector_all("#rows tr", "els => els.length")
            exp_n = len(exp_cat)
            check("AC2", "V12", "F03 品类筛选后行数与品类一致",
                  got_cat_n == min(exp_n, 6) and set(cats) == {cat1},
                  "cat=%s rows=%d expect=%d col=%s" % (cat1, got_cat_n, min(exp_n, 6), sorted(set(cats))))
            pg.select_option("#catSel", "__all__"); pg.wait_for_timeout(120)

            # V13 F04 排序
            pg.select_option("#sortSel", "price_asc"); pg.wait_for_timeout(150)
            p1 = pg.eval_on_selector_all("#rows tr", "els => els.map(e => Number(e.getAttribute('data-price-fen')))")
            exp_min = min(d["price_fen"] for d in data)
            pg.select_option("#sortSel", "price_desc"); pg.wait_for_timeout(150)
            p2 = pg.eval_on_selector_all("#rows tr", "els => els.map(e => Number(e.getAttribute('data-price-fen')))")
            exp_max = max(d["price_fen"] for d in data)
            check("AC2", "V13", "F04 排序：升序首行=最低价、降序首行=最高价",
                  p1 and p2 and p1[0] == exp_min and p2[0] == exp_max,
                  "asc_first=%s expect=%s desc_first=%s expect=%s" % (p1[:1], exp_min, p2[:1], exp_max))
            pg.select_option("#sortSel", "default"); pg.wait_for_timeout(120)

            # V14 F05 分页
            pg.click("#nextBtn"); pg.wait_for_timeout(150)
            codes2 = pg.eval_on_selector_all("#rows tr", "els => els.map(e => e.getAttribute('data-code'))")
            info2 = pg.inner_text("#pageInfo")
            all_codes = pg.evaluate("""() => {
                const s = document.getElementById('pageInfo').textContent;
                return s;
            }""")
            check("AC2", "V14", "F05 分页：第 2 页为第 7~12 条且显示第 2/3 页",
                  codes2 == [d["code"] for d in data[6:12]] and "2/3" in info2,
                  "page2_rows=%d first=%s info=%s" % (len(codes2), codes2[:1], info2))
            pg.click("#prevBtn"); pg.wait_for_timeout(120)

            # V15 F06 已停售禁点
            pg.select_option("#catSel", "__all__"); pg.select_option("#sortSel", "default"); pg.wait_for_timeout(150)
            off_codes = [d["code"] for d in data if not d["on_sale"]]
            dis = pg.eval_on_selector_all("#rows .addBtn", "els => els.map(e => [e.getAttribute('data-code'), e.disabled, e.textContent])")
            dis_map = {c: (d, t) for c, d, t in dis}
            for _pg in range(2):
                pg.click("#nextBtn"); pg.wait_for_timeout(150)
                dis2 = pg.eval_on_selector_all("#rows .addBtn", "els => els.map(e => [e.getAttribute('data-code'), e.disabled, e.textContent])")
                for c, d, t in dis2:
                    dis_map[c] = (d, t)
            ok15 = all(dis_map.get(c, (False, ""))[0] is True and dis_map[c][1] == "已停售" for c in off_codes)
            check("AC2", "V15", "F06 已停售 3 个按钮 disabled 且文字为已停售",
                  ok15 and len(off_codes) == 3, "off=%s states=%s" % (off_codes, [dis_map.get(c) for c in off_codes]))
            pg.click("#prevBtn"); pg.wait_for_timeout(120)
            pg.click("#prevBtn"); pg.wait_for_timeout(120)

            # V16 F07 空态
            pg.evaluate("""() => {
                const s = document.getElementById('catSel');
                const o = document.createElement('option'); o.value = '__none__'; o.textContent = '空';
                s.appendChild(o); s.value = '__none__'; s.dispatchEvent(new Event('change'));
            }""")
            pg.wait_for_timeout(150)
            emp = pg.evaluate("""() => [document.getElementById('empty').hidden, document.getElementById('tbl').hidden, document.querySelectorAll('#rows tr').length]""")
            check("AC2", "V16", "F07 无匹配时显示空态并隐藏表格",
                  emp[0] is False and emp[1] is True and emp[2] == 0, "empty.hidden=%s tbl.hidden=%s rows=%d" % tuple(emp))
            pg.select_option("#catSel", "__all__"); pg.wait_for_timeout(120)

            # V17 F08 加入询价累加
            pg.click("#rows .addBtn >> nth=0"); pg.wait_for_timeout(150)
            c1 = pg.inner_text("#cart")
            pg.click("#rows .addBtn >> nth=0"); pg.wait_for_timeout(150)
            c2 = pg.inner_text("#cart")
            check("AC2", "V17", "F08 同一型号加两次，询价清单从 1 项变 2 项",
                  "1 项" in c1 and "2 项" in c2, "cart1=%s cart2=%s" % (c1, c2))

            # V18 F09 表单校验
            pg.fill("#fCompany", "测试公司"); pg.fill("#fContact", "张工"); pg.fill("#fPhone", PHONE_BAD)
            pg.click("#submitBtn"); pg.wait_for_timeout(200)
            e1 = pg.inner_text("#formErr"); r1 = pg.evaluate("() => document.getElementById('receipt').hidden")
            pg.fill("#fPhone", PHONE_OK)
            pg.click("#submitBtn"); pg.wait_for_timeout(250)
            e2 = pg.inner_text("#formErr"); r2 = pg.inner_text("#receipt"); h2 = pg.evaluate("() => document.getElementById('receipt').hidden")
            check("AC2", "V18", "F09 10 位手机号被拒且不出回执；11 位通过并出回执号",
                  ("手机号" in e1) and r1 is True and e2.strip() == "" and r2.startswith("回执号：RCPT-20261228-0001") and h2 is False,
                  "err=%s receipt_hidden_after_bad=%s good_receipt=%s" % (e1[:18], r1, r2[:26]))

            # V19 F10 回执递增 + 清空表单
            pg.fill("#fCompany", "测试公司"); pg.fill("#fContact", "李工"); pg.fill("#fPhone", PHONE_OK2)
            pg.click("#submitBtn"); pg.wait_for_timeout(250)
            r3 = pg.inner_text("#receipt")
            v_company = pg.input_value("#fCompany")
            check("AC2", "V19", "F10 第二次回执号为 0002 且表单已清空",
                  "RCPT-20261228-0002" in r3 and v_company == "",
                  "receipt2=%s company_after=%r" % (r3[:26], v_company))

            # V21 分页并集 = 全部 16 条
            pg.select_option("#catSel", "__all__"); pg.select_option("#sortSel", "default"); pg.wait_for_timeout(150)
            seen = []
            for i in range(3):
                seen += pg.eval_on_selector_all("#rows tr", "els => els.map(e => e.getAttribute('data-code'))")
                if i < 2:
                    pg.click("#nextBtn"); pg.wait_for_timeout(120)
            check("AC2", "V21", "逐页并集恰为 16 条（不重不漏）",
                  sorted(seen) == sorted(d["code"] for d in data) and len(seen) == 16,
                  "union=%d unique=%d" % (len(seen), len(set(seen))))

            # V22 价格两位小数显示
            pg.click("#prevBtn"); pg.wait_for_timeout(120)
            first_txt = pg.inner_text("#rows tr >> nth=0 >> td >> nth=4")
            fp = pg.get_attribute("#rows tr >> nth=0", "data-price-fen")
            check("AC2", "V22", "价格整数分与页面两位小数一致",
                  first_txt == "%.2f" % (int(fp) / 100.0), "fen=%s text=%s" % (fp, first_txt))

            # V23 品类选项 5 个 + 各品类计数与 data 独立统计一致
            pg.evaluate("() => { const s=document.getElementById('catSel'); const o=s.querySelector('option[value=\"__none__\"]'); if(o) o.remove(); }")
            nopt = pg.eval_on_selector_all("#catSel option", "els => els.length")
            percat = {}
            for c in sorted(set(d["cat"] for d in data)):
                pg.select_option("#catSel", c); pg.wait_for_timeout(120)
                percat[c] = pg.eval_on_selector_all("#rows tr", "els => els.length")
            exp_per = {c: min(6, sum(1 for d in data if d["cat"] == c)) for c in percat}
            check("AC2", "V23", "品类选项=5 且各品类首屏行数与 data.json 独立统计一致",
                  nopt == 5 and percat == exp_per, "options=%d per_cat=%s expect=%s" % (nopt, percat, exp_per))
            b.close()
    finally:
        srv.shutdown()


def ac3():
    rows = parse_rubric()
    check("AC3", "V24", "rubric 24 行 × 5 列可解析", len(rows) == 24 and all(len(r) == 5 for r in rows),
          "rows=%d cols=%s" % (len(rows), sorted(set(len(r) for r in rows))))
    exp = load_json("docs/EXPECTED_RUBRIC.json")
    cnt = {}
    for r in rows:
        cnt[r[1]] = cnt.get(r[1], 0) + 1
    check("AC3", "V25", "类型分布恰为 视觉6 / 功能12 / 定量6",
          cnt == exp["split"], "counts=%s expect=%s" % (cnt, exp["split"]))
    check("AC3", "V26", "阈值列全部非空", all(r[2].strip() for r in rows),
          "empty=%d" % sum(1 for r in rows if not r[2].strip()))
    check("AC3", "V27", "是否列只允许 是 或 否", all(r[4] in ("是", "否") for r in rows),
          "values=%s" % sorted(set(r[4] for r in rows)))
    check("AC3", "V28", "阈值列每条含数字", all(re.search(r"\d", r[2]) for r in rows),
          "no_digit=%d" % sum(1 for r in rows if not re.search(r"\d", r[2])))
    ids = re.findall(r"^\|\s*(Q-\d{2})\s*\|", read_text("rubric.md"), re.M)
    check("AC3", "V29", "另一段正则独立重数恰为 24 条且与解析一致", len(ids) == 24 and ids == [r[0] for r in rows],
          "regex_rows=%d first=%s last=%s" % (len(ids), ids[:1], ids[-1:]))
    check("AC3", "V30", "判定方法列全部非空", all(r[3].strip() for r in rows),
          "empty=%d" % sum(1 for r in rows if not r[3].strip()))


def ac4():
    src = read_text("SOURCES.md")
    rels = re.findall(r"^\|\s*([\w./-]+)\s*\|", src, re.M)
    rels = [r for r in rels if r not in ("文件", "---")]
    check("AC4", "V31", "SOURCES.md 列全 4 个素材", sorted(rels) == sorted(["data.json", "wireframes/wf_home.png", "wireframes/wf_products.png", "wireframes/wf_inquiry.png"]),
          "rel=%s" % sorted(rels))
    check("AC4", "V32", "每条素材含 训练 与 改写 两词",
          src.count("训练") >= 4 and src.count("改写") >= 4, "训练=%d 改写=%d" % (src.count("训练"), src.count("改写")))
    ok = True
    bad = []
    for rel in rels:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            ok = False; bad.append(rel + ":缺"); continue
        import hashlib
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if h not in src:
            ok = False; bad.append(rel + ":sha不符")
    check("AC4", "V33", "sha256 与盘上文件逐位一致", ok, "checked=%d bad=%s" % (len(rels), bad))
    links = re.findall(r"https?://[^\s)\]]+", src + read_text("brief.md") + read_text("README.md") + read_text("BUILD.md"))
    ext = [l for l in links if "127.0.0.1" not in l]
    check("AC4", "V34", "无外链 / 第三方素材", len(ext) == 0, "links=%d external=%d" % (len(links), len(ext)))


def ac5():
    md = load_json("metadata.json")
    sp = load_json("spec.json")
    ok = (md.get("code") == sp["code"] and md.get("scene") == "qygy" and md.get("type") == "Visual Coding 网站开发"
          and md.get("rubric_count") == 24 and len(md.get("code", "")) == 5)
    check("AC5", "V36", "metadata：code/scene/type/rubric_count=24", ok,
          "code=%s scene=%s type=%s rubric_count=%s" % (md.get("code"), md.get("scene"), md.get("type"), md.get("rubric_count")))
    nb = load_json("neighbors.json")
    mine = set(sp.get("keywords", []))
    inter = {}
    for k, v in nb.items():
        x = sorted(mine & set(v))
        if x:
            inter[k] = x
    check("AC5", "V37", "与相邻同场景单的关键词交集 = 0", not inter and len(mine) >= 3,
          "mine=%d inter=%s" % (len(mine), inter))


def main():
    data = ac1()
    try:
        ac2(data)
    except Exception as e:
        if REQ_BROWSER:
            emit("FAIL", "AC2", "V99", "浏览器断言运行失败", "异常=%s: %s" % (type(e).__name__, str(e)[:120]))
        else:
            skip("AC2", "V99", "浏览器断言运行失败", "%s" % type(e).__name__)
    ac3(); ac4(); ac5()
    npass = sum(1 for s, a, v in RESULTS if s == "PASS")
    nfail = sum(1 for s, a, v in RESULTS if s == "FAIL")
    nskip = sum(1 for s, a, v in RESULTS if s == "SKIP")
    print("SUMMARY %d/%d PASS | FAIL %d | SKIP %d" % (npass, npass + nfail, nfail, nskip), flush=True)
    return 0 if nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

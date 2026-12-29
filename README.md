# 鼎厨不锈钢设备有限公司 官网（企业官网 · 中等 · #00071）

Visual Coding 造题一件：**原始需求 / 输入素材 / 参考成品 / 验收 rubric** 四部分齐全。

- `brief.md` —— 原始需求（R1→R3 三轮演进，16 个功能点 F01~F10）
- `data.json` —— 输入素材：16 个型号 × 6 字段（code / name / cat / spec / price_fen / on_sale）
- `wireframes/` —— 3 张线框 PNG（首页 / 产品页 / 询价页）
- `reference/` —— 参考成品（index.html + styles.css + app.js，零第三方前端库）
- `rubric.md` —— 24 条 rubric（视觉 6 / 功能 12 / 定量 6），每条是/否可判
- `SOURCES.md` —— 素材来源与授权（覆盖训练并允许改写）
- `tools/verify.py` —— 30 条断言（每条带 [ACn] 锚点）
- `tools/mutate.py` / `tools/inject.py` —— 变异与注入自测
- `docs/` —— 验收说明 ACCEPTANCE.md、验证矩阵、双平台日志

## 起服务

    cd reference && python -m http.server 8000
    浏览器打开 http://127.0.0.1:8000/

## 复跑自检

    python tools/verify.py --require-browser
    python -m pytest tests -q
    python tools/mutate.py
    python tools/inject.py

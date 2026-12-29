# 构建说明（BUILD）

1. 运行环境：Python 3.11+；断言需要 Playwright（`pip install playwright && playwright install chromium`）。
2. 生成数据：`python tools/gen.py`（把 spec.json 里的 16 个型号写进 data.json，幂等）。
3. 起参考成品：`cd reference && python -m http.server 8000`，或直接 `python -m http.server` 后打开 index.html。
4. 无构建步骤、无前端框架、无 CDN，不联网可跑。

## 目录

    brief.md  data.json  rubric.md  metadata.json  neighbors.json  SOURCES.md
    reference/{index.html,styles.css,app.js}
    wireframes/{wf_home.png,wf_products.png,wf_inquiry.png}
    tools/{gen.py,verify.py,mutate.py,inject.py,build_docs.py,pack.py,pii_scan.py}
    tests/test_b1.py
    docs/

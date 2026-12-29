# 验证矩阵（AC → 断言编号 → 硬阈值 → 复核命令）

| AC | 断言编号 | 硬阈值 | 复核命令 |
|---|---|---|---|
| AC1 | V01 V02 V03 V04 V05 V35 | brief ≥800 字；data 16 条×6 字段；rubric 24 行；reference 3 文件非空；PNG ≥5KB；文本文件纯 LF | python tools/verify.py |
| AC2 | V06 V07 V08 V09 V10 V11 V12 V13 V14 V15 V16 V17 V18 V19 V20 V21 V22 V23 | http=200；外网 0；console 0；scrollWidth≤375；可交互≤2000ms；F01~F10 逐条 | python tools/verify.py |
| AC3 | V24 V25 V26 V27 V28 V29 V30 | 24 行×5 列；视觉6/功能12/定量6；阈值含数字；是/否；另一正则同数 | python tools/verify.py |
| AC4 | V31 V32 V33 V34 | 4 素材全列；含训练+改写；sha256 逐位；外部链接 0 | python tools/verify.py |
| AC5 | V36 V37 | code/scene/type/24；与相邻单关键词交集=0 | python tools/verify.py |

## 变异与注入（故意改坏 → 必须变红）

| 编号 | 改坏什么 | 预期结果 |
|---|---|---|
| M01 | app.js 品类筛选失效 | V12 必红 |
| M02 | app.js 升序变降序 | V13 必红 |
| M03 | app.js 已停售不禁点 | V15 必红 |
| M04 | app.js 加询价不累加 | V17 必红 |
| M05 | app.js 回执号恒为 0001 | V19 必红 |
| M06 | app.js 手机号位数校验被放宽 | V18 必红 |
| I01 | 删 rubric.md | V03 必红 |
| I02 | data.json 删一个字段 | V02 必红 |
| I03 | SOURCES.md 改一位 sha256 | V33 必红 |
| I04 | 删一张线框 PNG | V05 必红 |
| I05 | README.md 写成 CRLF 字节 | V35 必红 |

## 判据有判别力（正向自证）

- V11/V12/V13/V21/V23 的期望值全部由 data.json 独立算出，与浏览器 DOM 的 data-code / data-price-fen 比对（两路不同源）
- V18 断言 10 位手机号被拒后 #receipt 仍 hidden（反向对照：合法 11 位 V18/V19 必须出现回执号）
- V16 空态：注入一个无匹配品类必须显示 #empty 并隐藏 #tbl（否则「表格一直空着」也会通过）

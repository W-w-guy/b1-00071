# 验收说明（ACCEPTANCE）

订单编号：8350 · 题号 #00071 · 企业官网 · Visual Coding 网站开发 · 中等

【验收证据（四元组）】

AC1 原文：一道完整的「企业官网·Visual Coding 网站开发·中等」题：原始需求、输入素材、参考成品、rubric 四部分齐全，放一个目录/仓库。
判定方式：一道完整的「企业官网·Visual Coding 网站开发·中等」题：原始需求、输入素材、参考成品、rubric 四部分齐全，放一个目录/仓库。 —— 路径一：对交付目录逐项断言 brief.md ≥800 字（含 R1→R3 与 F01~F10 逐条在文中）、data.json 16 条 × 6 字段（code/name/cat/spec/price_fen/on_sale）、rubric.md 24 条 Q-01..Q-24、reference/ 3 个文件非空、wireframes/ 3 张 PNG ≥5KB；路径二：把包复制到全新临时目录起服务复读同一批四部分（磁盘清单与起服务后的复读是两条各自独立的依据）。压边界：brief 下限 800 字、data 恰 16 条 × 6 字段（已停售恰 3 个）、rubric 恰 24 条、单张 PNG 下限 5120 字节、文本文件含 CRLF 的数量上限 0。反向对照：删 rubric.md 必须报 V03 红、data.json 删 price_fen 必须报 V02 红——若删了还全绿，说明断言没咬住。反证：注入 I01（删 rubric.md）与 I02（删 price_fen）必须变红。逐对象：brief/data/rubric/reference/wireframes 五类逐个打印字数、条数、字节数。
复核命令：python tools/verify.py    # 33 条断言，逐条 [ACn] 锚点
实际输出原文：
[PASS] [AC1] V01 brief.md 存在且 ≥800 字且含 R1-R3 与全部 F01~F10 | brief.md=1200 字 feats=10/10 缺=[]
[PASS] [AC1] V02 data.json 16 条 × 6 字段 | rows=16 fields=cat,code,name,on_sale,price_fen,spec sold_out=3
[PASS] [AC1] V03 rubric.md 24 条（Q-01..Q-24） | rows=24 first=Q-01 last=Q-24
[PASS] [AC1] V04 参考成品 3 文件存在且非空 | index.html=2884B styles.css=1637B app.js=4963B
[PASS] [AC1] V05 3 张线框 PNG 存在且 ≥5KB | wf_home.png=25555B wf_products.png=24314B wf_inquiry.png=21298B
[PASS] [AC1] V35 被校验的文本文件全部纯 LF（无 CRLF） | 含 CRLF 文件数=0 []

AC2 原文：参考成品能在干净环境启动运行，与原始需求逐条对应，达可交付水准。
判定方式：参考成品能在干净环境启动运行，与原始需求逐条对应，达可交付水准。 —— 路径一：把包复制到全新临时目录起 http 服务（python3 标准库），Playwright 真开浏览器读 DOM：http=200 且三张首页卡、外网请求 0（只有 127.0.0.1）、console 报错 0、375px 视口 scrollWidth ≤ 375、可交互 ≤2000ms，再按 brief.md 的 F01~F10 逐条真点；路径二：期望值全由 data.json 独立算出（首屏 6 条编号、升序最低价、降序最高价、各品类条数、16 条并集），与浏览器 DOM 上的 data-code / data-price-fen 比对（data.json 与浏览器 DOM 是两条各自独立的依据）。压边界：scrollWidth 上限 375、可交互上限 2000ms、分页每页 6 条（3 页共 16 条）、手机号必须恰 11 位（10 位必拒）、已停售恰 3 个按钮 disabled。反向对照：10 位手机号必须被拒且 #receipt 仍 hidden，合法 11 位必须出回执号 RCPT-20261228-0001，否则「一律拒绝」也能让阻断断言全绿；品类切「全部」后必须回到 16 条。反证：变异 M01（品类筛选失效）必红 V12、M03（已停售不禁点）必红 V15、M05（回执号恒 0001）必红 V19。逐对象：16 条编号、各品类条数、3 个停售按钮逐个打印。
复核命令：python tools/verify.py    # 33 条断言，逐条 [ACn] 锚点
实际输出原文：
[PASS] [AC2] V06 全新目录 http=200 并渲染三张首页卡 | http=200 cards=3 fresh_dir=yes
[PASS] [AC2] V07 外网请求数 = 0 | requests=4 hosts=['127.0.0.1:62959'] external=0
[PASS] [AC2] V08 console 报错数 = 0 | console_errors=0
[PASS] [AC2] V09 375px 无横向滚动 | scrollWidth=375 <= 375
[PASS] [AC2] V10 首屏可交互 ≤ 2000 ms | interactive_ms=414
[PASS] [AC2] V20 F01 三张卡片内容由 data.json 渲染 | about=鼎厨不锈钢设备有限公司成立于 2008 年（虚构 products=共 16 个型号，覆盖 5 个品类。
[PASS] [AC2] V11 F02 第一页恰 6 行且编号等于 data.json 前 6 条 | rows=6 codes=['KT-7-101', 'KT-7-102', 'KT-7-103', 'KT-7-104', 'KT-7-105', 'KT-7-106']
[PASS] [AC2] V12 F03 品类筛选后行数与品类一致 | cat=灶具设备 rows=4 expect=4 col=['灶具设备']
[PASS] [AC2] V13 F04 排序：升序首行=最低价、降序首行=最高价 | asc_first=[180000] expect=180000 desc_first=[2180000] expect=2180000
[PASS] [AC2] V14 F05 分页：第 2 页为第 7~12 条且显示第 2/3 页 | page2_rows=6 first=['KT-7-107'] info=第 2/3 页（共 16 条）
[PASS] [AC2] V15 F06 已停售 3 个按钮 disabled 且文字为已停售 | off=['KT-7-104', 'KT-7-108', 'KT-7-114'] states=[(True, '已停售'), (True, '已停售'), (True, '已停售')]
[PASS] [AC2] V16 F07 无匹配时显示空态并隐藏表格 | empty.hidden=False tbl.hidden=True rows=0
[PASS] [AC2] V17 F08 同一型号加两次，询价清单从 1 项变 2 项 | cart1=已加入询价：1 项 KT-7-101 cart2=已加入询价：2 项 KT-7-101
[PASS] [AC2] V18 F09 10 位手机号被拒且不出回执；11 位通过并出回执号 | err=请填写 11 位手机号 receipt_hidden_after_bad=True good_receipt=回执号：RCPT-20261228-0001（已收到
[PASS] [AC2] V19 F10 第二次回执号为 0002 且表单已清空 | receipt2=回执号：RCPT-20261228-0002（已收到 company_after=''
[PASS] [AC2] V21 逐页并集恰为 16 条（不重不漏） | union=16 unique=16
[PASS] [AC2] V22 价格整数分与页面两位小数一致 | fen=780000 text=7800.00
[PASS] [AC2] V23 品类选项=5 且各品类首屏行数与 data.json 独立统计一致 | options=5 per_cat={'制冷设备': 4, '消毒清洗': 4, '灶具设备': 4, '调理设备': 4} expect={'制冷设备': 4, '消毒清洗': 4, '灶具设备': 4, '调理设备': 4}

AC3 原文：rubric 对视觉、功能、定量结果各有可判定（是/否）的达标条件。
判定方式：rubric 对视觉、功能、定量结果各有可判定（是/否）的达标条件。 —— 路径一：解析 rubric.md 表格 24 行 × 5 列（编号/类型/阈值/判定方法/是否）；路径二：与包内独立的手写期望常量 docs/EXPECTED_RUBRIC.json（行数 24 与 视觉6/功能12/定量6 的字面量，不由 rubric.md 生成）逐条比对——一条从 rubric.md 解析得到，一条由手写常量给出，是两条各自独立的依据。压边界：行数恰 24、类型分布恰 视觉 6 / 功能 12 / 定量 6、是否列只允许「是」或「否」、阈值列每条必须含数字。反向对照：把某条的是否列写成「或许」必须报 V27 红；把阈值列的数字删掉必须报 V28 红——否则「恒判是」也能过。反证：注入 I01（删 rubric.md）必须报 V03/V24 红。逐对象：24 条 Q-01..Q-24 逐行打印类型与阈值。
复核命令：python tools/verify.py    # 33 条断言，逐条 [ACn] 锚点
实际输出原文：
[PASS] [AC3] V24 rubric 24 行 × 5 列可解析 | rows=24 cols=[5]
[PASS] [AC3] V25 类型分布恰为 视觉6 / 功能12 / 定量6 | counts={'视觉': 6, '功能': 12, '定量': 6} expect={'视觉': 6, '功能': 12, '定量': 6}
[PASS] [AC3] V26 阈值列全部非空 | empty=0
[PASS] [AC3] V27 是否列只允许 是 或 否 | values=['是']
[PASS] [AC3] V28 阈值列每条含数字 | no_digit=0
[PASS] [AC3] V29 另一段正则独立重数恰为 24 条且与解析一致 | regex_rows=24 first=['Q-01'] last=['Q-24']
[PASS] [AC3] V30 判定方法列全部非空 | empty=0

AC4 原文：附素材来源与授权说明（覆盖训练并允许改写）。
判定方式：附素材来源与授权说明（覆盖训练并允许改写）。 —— 路径一：SOURCES.md 逐条列 4 个素材（data.json + 3 张线框 PNG），每条含「训练」与「改写」两词，对 4 个文件重算 sha256 与文档里记的逐位比对；路径二：正则扫 SOURCES.md/brief.md/README.md/BUILD.md 的外链，除 127.0.0.1 本机地址外必须为 0（文档声明与磁盘文件哈希是两条各自独立的依据）。压边界：素材恰为 4 个、授权两词在文档里各出现 ≥4 次、sha256 恰 64 位十六进制逐位相等、外部链接上限 0。反向对照：改掉一位 sha 必须报 V33 红；加一条外链必须报 V34 红。反证：注入 I03（SOURCES.md 改一位 sha）必须报 V33 红。逐对象：4 个素材逐个打印文件名与哈希比对结果。
复核命令：python tools/verify.py    # 33 条断言，逐条 [ACn] 锚点
实际输出原文：
[PASS] [AC4] V31 SOURCES.md 列全 4 个素材 | rel=['data.json', 'wireframes/wf_home.png', 'wireframes/wf_inquiry.png', 'wireframes/wf_products.png']
[PASS] [AC4] V32 每条素材含 训练 与 改写 两词 | 训练=5 改写=5
[PASS] [AC4] V33 sha256 与盘上文件逐位一致 | checked=4 bad=[]
[PASS] [AC4] V34 无外链 / 第三方素材 | links=1 external=0

AC5 原文：属指定场景与题型，不与其他单重复。
判定方式：属指定场景与题型，不与其他单重复。 —— 路径一：metadata.json 断言 code=00071（五位前导零原样）、scene=qygy、type=Visual Coding 网站开发、rubric_count=24；路径二：本单关键词集合与 neighbors.json 里其余 8 个同场景单的关键词集合求交集，必须为空（metadata.json 与 neighbors.json 是两条各自独立的依据）。压边界：code 必须五位且前导零不能丢、keywords ≥3 个、交集上限 0。反向对照：把 scene 改成别的词必须报 V36 红；把关键词写成与邻单相同必须报 V37 红。逐对象：场景 / 题型 / 题号 / 关键词交集 四项逐个打印。
复核命令：python tools/verify.py    # 33 条断言，逐条 [ACn] 锚点
实际输出原文：
[PASS] [AC5] V36 metadata：code/scene/type/rubric_count=24 | code=00071 scene=qygy type=Visual Coding 网站开发 rubric_count=24
[PASS] [AC5] V37 与相邻同场景单的关键词交集 = 0 | mine=6 inter={}


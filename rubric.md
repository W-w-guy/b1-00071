# 验收 rubric（24 条）

| 编号 | 类型 | 阈值 | 判定方法 | 是否 |
|---|---|---|---|---|
| Q-01 | 视觉 | 首屏 h1 字号 ≥ 1.5 rem（24px） | 读 h1 的 computedStyle.fontSize 是否 ≥ 24px | 是 |
| Q-02 | 视觉 | 三张卡片在 1280px 下三列并排（同一行） | 比较三张卡片 getBoundingClientRect().top 是否相同 | 是 |
| Q-03 | 视觉 | 正文与背景对比度 ≥ 4.5:1 | 取 body 文本色与背景色计算 WCAG 对比度 | 是 |
| Q-04 | 视觉 | 375px 视口下无横向滚动（scrollWidth ≤ 375） | playwright 设视口 375px 读 scrollWidth | 是 |
| Q-05 | 视觉 | 已停售按钮为灰色（disabled 且背景与可用按钮 2 种颜色不同） | 比较 disabled 与可用按钮的 computedStyle.backgroundColor | 是 |
| Q-06 | 视觉 | 表格每行高度 ≥ 32px，不拥挤 | 读 tbody tr 的 getBoundingClientRect().height | 是 |
| Q-07 | 功能 | 数据来自 data.json（改 data.json 第 1 条 price_fen 后刷新，表格价格 1 处跟着变） | 改 data.json 第 1 条 price_fen 后刷新读表格 | 是 |
| Q-08 | 功能 | 品类下拉恰有 5 个选项（全部 + 4 个品类） | 读 #catSel options.length | 是 |
| Q-09 | 功能 | 选 1 个品类后表格只显示该品类（且 1 页条数等于 data.json 里该品类前 6 条） | 选一个品类后数 tbody tr 与 code | 是 |
| Q-10 | 功能 | 排序切到价格升序后首行是最低价（降序则首行是最高价，2 种都要试） | 读首行 data-price-fen 与全量最小值比较 | 是 |
| Q-11 | 功能 | 排序切到名称后按名称升序（第 1 行与前 6 行均有序） | 读首行名称与 sort 后第一个名称比较 | 是 |
| Q-12 | 功能 | 分页每页 6 条，翻到第 2 页显示第 7~12 条 | 数 tbody tr 数量与第 1 行 code | 是 |
| Q-13 | 功能 | 第 1 页时上一页 disabled，最后一页时下一页 disabled | 读 prevBtn/nextBtn 的 disabled 属性 | 是 |
| Q-14 | 功能 | 已停售 3 个按钮 disabled 且文字为「已停售」，点击后询价清单仍 0 项 | 对停售行按钮 click 后读 #cart | 是 |
| Q-15 | 功能 | 无结果时显示空态（1 条提示）并隐藏表格 | 选一个无匹品类（构造数据）后读 #empty 与 #tbl 的 hidden | 是 |
| Q-16 | 功能 | 点「加入询价」后下方出现「已加入询价：1 项」，再点一次变 2 项 | 点击两次读 #cart 文本 | 是 |
| Q-17 | 功能 | 表单手机号 10 位时被拒并显示错误提示，且回执号 0 条 | 填 10 位手机号提交后读 #formErr 与 #receipt.hidden | 是 |
| Q-18 | 功能 | 表单合法提交后出现回执号 RCPT-20261228-0001 且 3 个输入框清空 | 提交后读 #receipt 文本与 input.value | 是 |
| Q-19 | 定量 | 16 个型号全部覆盖（代码 SY/QY-6-101..116 不重不漏） | 读 data.json 与页面 code 集合比对计数 | 是 |
| Q-20 | 定量 | 价格用整数分存储，页面显示两位小数（如 18600.00） | 读 data-price-fen 与单元格文本换算比对 | 是 |
| Q-21 | 定量 | 筛选某品类后条数与 data.json 独立统计一致（4 个品类各 1 次） | 对每个品类分别统计并比对 | 是 |
| Q-22 | 定量 | 翻页后总条数不丢（各页 code 并集 = 全部 16 条） | 逐页收集 code 求并集 | 是 |
| Q-23 | 定量 | 回执号序号严格递增（第 1 次 0001、第 2 次 0002） | 连续提交两次读回执号 | 是 |
| Q-24 | 定量 | 外网请求数 = 0（只有 127.0.0.1） | 监听 page.on('request') 域名集合 | 是 |

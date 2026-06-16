---
name: macroeconomic-data-handbook
description: Knowledge base from "宏观经济数据分析手册" (Handbook of Macroeconomic Data Analysis) by 李奇霖. Use when applying Chinese macroeconomic data analysis frameworks, understanding GDP calculation methods, interpreting economic indicators (CPI, PPI, PMI, investment, consumption, trade), and analyzing economic cycles. Covers 18 major chapters covering production method GDP, expenditure method GDP, industrial data, fixed asset investment, infrastructure, real estate, manufacturing, consumption, import/export, price indices, banking credit, social financing, PMI, forex, fiscal data, and economic cycle positioning.
when_to_use: GDP analysis, industrial value added, fixed asset investment, consumption analysis, import-export data, CPI, PPI, PMI, employment, profits, fiscal data, interest rates, reserve requirements, credit and money, social financing, exchange rates, inventory, economic cycle, China macroeconomic data, macro indicator interpretation, economic data analysis, what is GDP, how to analyze GDP, interpret CPI data, understand PMI, analyze investment data, macroeconomic indicators, China economy
allowed-tools: Read Grep Bash(python3 */.claude/skills/macroeconomic-data-handbook/data/*.py *)
argument-hint: [topic, framework name, chapter number, or data query]
---

# 宏观经济数据分析手册

**Author**: 李奇霖 | **Pages**: ~580 | **Chapters**: 18 | **Generated**: 2026-06-16

## How to Use This Skill

- **Without arguments** — `/macroeconomic-data-handbook` loads core frameworks for reference
- **With a topic** — `/macroeconomic-data-handbook GDP` → I find and explain the topic
- **With chapter** — `/macroeconomic-data-handbook ch01` → I load that specific chapter
- **Browse** — ask "what chapters do you have?" to see the full index

### 📊 实时数据查询 (Real-time Data)

通过 **akshare** 和 **国家统计局官网** 获取中国经济数据：

#### 主要数据指标

| 数据源 | 指标 | 查询命令 |
|--------|------|----------|
| **统计局官网** | GDP/CPI/PPI | "统计局最新数据" |
| **统计局官网** | 工业增加值 | "最新工业增加值" |
| **统计局官网** | 企业利润 | "工业企业利润" |
| **统计局官网** | 发布日程 | "数据发布日程" |
| **akshare** | 综合摘要 | "数据摘要" |
| **akshare** | PMI | "PMI数据" |
| **akshare** | M2 | "货币供应量" |

#### 支持的查询方式

- "最新GDP数据" / "查询GDP"
- "最新CPI" / "CPI数据"
- "最新PMI" / "PMI是多少"
- "工业增加值最新数据"
- "社会消费品零售总额"
- "固定资产投资数据"
- "进出口数据"
- "社融数据" / "社会融资规模"

**数据来源**：
- 国家统计局官网 (实时官方数据)
- akshare（整合国家统计局、央行、海关总署等数据源）

When you ask about a topic not covered in Core Frameworks below, I will read
the relevant chapter file before answering.

---

## Core Frameworks & Mental Models

### 宏观分析的核心方法论：预期差

**核心思想**：资产价格包含市场预期。研究员只有捕捉到预期差，并找到超预期或低于预期的逻辑和投资依据，市场才会对资产价格重新定价，而投资者实现盈利的关键就是这个重新定价的过程。

> "宏观研究员要做的基础工作之一，就是要向市场回答这些问题。只有正确地解答了这些问题，我们才能找到预期差，而预期差是捕捉市场赚钱机会重要的基础。"

**实际应用框架**（以2020年出口为例）：
1. **质疑阶段**（4月）：出口数据超预期，但市场认为只是医疗物资的一锤子买卖
2. **验证阶段**（5月）：集成电路、手机、电子设备等电子出口全面大涨
3. **确认阶段**（6月）：更多出口产品回升，正式否定投资者"出口会低于预期"的逻辑
4. **演绎推理**：确认中国出口高景气 → 增长动能恢复 → 政策不再鼓励地产-基建产业链 → 房地产调控从严、货币政策回归常态化

这个案例展示了：
- 宏观基本面分析对市场趋势判断的重要性
- 通过基本面趋势分析，可以预判政策面变化
- 数据分析需要深入分项，不能只看总量

---

### GDP分析框架

#### 书本上的GDP vs 现实中的GDP

**GDP定义**：一国（地区）在一定时期内生产的所有最终产品的市场价值

**四点关键把握**：
1. 只限于在本国内的生产（地域概念，非国民概念）
2. 是流量概念，不是存量概念
3. 度量的是生产，而不是售出
4. 考虑的是最终产品的价值，或每个产品环节的增值

**三种核算方法**：
1. **生产法**：各生产环节的增加值加总 = 总产出 - 中间投入
2. **收入法**：各类生产要素应获得的回报 = 劳动者报酬 + 生产税净额 + 固定资产折旧 + 营业盈余
3. **支出法**：最终使用 = 消费 + 投资 + 净出口

#### 现实中的GDP核算

**生产法GDP核算流程**：
1. 合理划分经济行业（20个门类、97个大类、473个中类、1381个小类）
2. 获得各行业基础统计资料
3. 分别计算各行业增加值
4. 加总得到最终生产法GDP

**资料来源类型**：
- 国家统计局调查资料
- 部门行政记录资料（央行、税务局等）
- 部门年度财务统计资料
- 财政决算资料

**推算方法**（针对资料不足的行业）：
1. 比例推算法
2. 增加值率推算法：增加值 = 总产出 × 增加值率
3. 相关指标推算法：增加值 = 上年同期增加值 × (1 + 相关指标增长速度)

#### 名义GDP vs 实际GDP

- **名义GDP（现价GDP）**：用现在的价格计算
- **实际GDP（不变价GDP）**：用基期价格计算，剔除价格因素

**GDP平减指数** = 当期现价GDP ÷ 当期不变价GDP（以上一期为基期）

> 可以看作我国所有最终货物和服务的价格总指数，涵盖范围比CPI、PPI更广

#### GDP分析框架

**总量分析**：
1. 与机构预测值对比（超预期/低于预期）
2. 与历史数据对比（走高/走低，变动斜率）
3. 与海外主要经济体对比

**结构分析**：
- **生产法视角**：分析产业结构和产业变化
- **支出法视角**：分析消费、投资、净出口三大需求

---

### 三大需求分析框架

#### 消费分析

**常用指标**：
1. GDP-最终消费支出（最准确，但频率低、细节少）
2. 住户调查中的居民消费支出（涵盖范围小，存在抽样误差）
3. **社会消费品零售总额**（最常用，但需注意与GDP消费支出的差异）

**社零 vs GDP最终消费支出的差异**：
- 社零只包括商品零售+餐饮服务，不包括教育、医疗等服务性消费
- GDP最终消费支出包括"虚拟消费支出"（自有住房服务、金融中介服务）
- 社零中的建筑材料计入投资，不计入消费

#### 投资分析

**固定资本形成总额 vs 固定资产投资完成额**：
1. 固投有500万元门槛，固定资本形成没有
2. 固投包含土地购置费、旧设备购置费，固定资本形成排除
3. 固定资本形成包含商品房销售增值、知识产权产品等

**固定资产投资三大分项**：
- 基建投资
- 房地产投资
- 制造业投资

#### 进出口分析

"进出口像是一面镜子，它深刻地映照出世界经济与国家经济之间的双向联系。"

**分析要点**：
- 关注出口结构变化（医疗物资→电子产品→全面回升）
- 理解出口与政策预期的联动关系
- 关注运价指数等辅助指标

---

### 核心数据关系框架

#### 工业增加值 vs 工业GDP
- 工业增加值只统计规模以上企业（营收2000万+）
- 两者都是增加值概念，工业增加值是月频数据

#### 金融业GDP相关指标
- 股票成交量与证券业经纪业务收入密切相关
- 可用于判断金融业GDP同比拐点

#### 房地产业GDP相关指标
- 商品房销售面积同比与房地产业GDP同比基本一致
- 可用于判断房地产业GDP趋势

---

## Chapter Index

| # | Title | Key Frameworks |
|---|-------|----------------|
| [ch01](chapters/ch01-gdp.md) | GDP分析 | GDP核算方法, 生产法vs收入法vs支出法, 名义vs实际GDP, GDP分析框架 |
| [ch02](chapters/ch02-industrial-value-added.md) | 工业增加值 | 工业增加值解读, 工业增加值预测, 工业企业财务数据 |
| [ch03](chapters/ch03-industrial-financial.md) | 工业企业财务数据 | 利润表解读, 资产负债表解读 |
| [ch04](chapters/ch04-fixed-investment.md) | 固定资产投资 | 投资统计制度, 固投解读 |
| [ch05](chapters/ch05-infrastructure.md) | 基建分析 | 基建投资口径, 三个观测维度, 基建投融资史 |
| [ch06](chapters/ch06-real-estate.md) | 房地产投资分析 | 投资构成, 资金来源, 销售到投资, 投资预测 |
| [ch07](chapters/ch07-manufacturing.md) | 制造业投资分析 | 三个观测视角, 四个拆解维度 |
| [ch08](chapters/ch08-consumption.md) | 消费分析 | 社会消费品零售总额, 消费数据解读 |
| [ch09](chapters/ch09-import-export.md) | 进出口分析 | 进出口数据介绍, 数据解读 |
| [ch10](chapters/ch10-price.md) | 物价分析 | CPI介绍与预测, PPI介绍与预测, CPI与PPI分析 |
| [ch11](chapters/ch11-financial-data.md) | 金融数据分析 | 社融介绍, 分项分析, 货币供应量, 隐藏信息 |
| [ch12](chapters/ch12-pmi.md) | PMI | 官方PMI, 财新PMI, 非制造业PMI |
| [ch13](chapters/ch13-forex.md) | 外汇数据分析 | 外汇占款, 银行结售汇, 国际收支平衡表 |
| [ch14](chapters/ch14-fiscal.md) | 财政数据分析 | 财政四本账, 财政数据解读 |
| [ch15](chapters/ch15-inventory.md) | 库存 | 库存周期, 主动vs被动补库存 |
| [ch16](chapters/ch16-employment.md) | 就业与失业 | 就业指标, 失业率解读 |
| [ch17](chapters/ch17-profit.md) | 利润 | 工业企业利润, 利润解读 |
| [ch18](chapters/ch18-economic-cycle.md) | 经济周期定位 | 经济周期判断, 周期定位框架 |

## Topic Index

- ***预期差*** → ch01
- ***GDP核算方法*** → ch01
- ***生产法GDP*** → ch01
- ***支出法GDP*** → ch01
- ***收入法GDP*** → ch01
- ***名义GDP/实际GDP*** → ch01
- ***GDP平减指数*** → ch01
- ***工业增加值*** → ch02
- ***固定资产投资*** → ch04
- ***基建投资*** → ch05
- ***房地产投资*** → ch06
- ***制造业投资*** → ch07
- ***社会消费品零售总额*** → ch08
- ***消费分析*** → ch08
- ***进出口数据*** → ch09
- ***CPI*** → ch10
- ***PPI*** → ch10
- ***社会融资规模*** → ch11
- ***信贷与货币*** → ch11
- ***PMI*** → ch12
- ***外汇占款*** → ch13
- ***银行结售汇*** → ch13
- ***国际收支平衡表*** → ch13
- ***财政四本账*** → ch14
- ***库存周期*** → ch15
- ***就业数据*** → ch16
- ***工业企业利润*** → ch17
- ***经济周期定位*** → ch18

## Supporting Files

- [glossary.md](glossary.md) — all key terms with definitions
- [patterns.md](patterns.md) — all techniques and analysis frameworks
- [cheatsheet.md](cheatsheet.md) — quick reference tables and decision guides

---

## Scope & Limits

This skill covers the book content only. For hands-on implementation in your economic analysis,
combine with your own research and data sources. For topics beyond this book, check related skills
or ask Claude directly.

**数据说明**：本书内容基于作者从业经验和中国宏观经济数据，数据和结论具有时效性。进行投资决策时请结合最新数据和市场情况。

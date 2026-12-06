---
title: "FinFET / GAA / CFET 笔记：三维栅控的三级演进"
zotero_key: IB8ADHBW
updated: 2026-12-06 03:22:09
tags: [器件, TCAD, 半导体]
---

> 来源：Zotero 笔记 `IB8ADHBW`，更新于 2026-12-06 03:22:09。

# FinFET / GAA / CFET 笔记：三维栅控的三级演进

*2026-12-06 更新（FinFET 部分始于 2026-12-05）｜面向 DTCO / TCAD 学习｜依据：UC Berkeley 对 FinFET 起源的回顾、Intel 22nm 与 18A 资料、TSMC 16FF+ 与 N2 资料、Samsung 3nm GAA 发布、imec CFET 研究、科普中国、IEEE 综述。结构对比图为自制。*

## 0 一句话

三代器件解决的是同一个问题——**栅极对沟道的控制**：**FinFET** 把沟道立成鳍、用三面栅；**GAA / NSFET** 把沟道放平成堆叠纳米片、用四面栅；**CFET** 再把 n/p 两个器件垂直叠起来。包围得一代比一代彻底，工艺也一代比一代难。

## 1 为什么需要：平面器件的栅控危机

平面 MOSFET 的栅极只压在沟道上方。当栅长 L 缩到 20 nm 以下，漏端电场穿透进沟道深处，栅极逐渐“管不住”沟道，出现**短沟道效应（SCE）**：

- **Vt roll-off**：阈值电压随 L 减小而下降；

- **DIBL**：漏压升高把源端势垒拉低，Vt 随 Vd 漂移；

- **亚阈摆幅退化**：SS ≈ 60 mV/dec × [1 + (C_dep + C_d)/C_ox]，室温理论下限为 60 mV/dec；

- **关态漏电上升**：Ioff 指数增长，静态功耗失控。

定量地，漏端扰动在沟道中按 exp(−x/λ) 衰减，特征长度

~~~
λ ≈ √( ε_Si / ε_ox · t_Si · t_ox )
~~~

要保证沟道中段仍由栅极主导，需要 **L ≥ 5~6 λ**。λ 正比于 √t_ox，所以栅介质必须随 L 一起变薄——这正是平面器件“缩不下去”的根源。出路依次是：**减薄 t_ox**（撞上隧穿极限）→ **提高介电常数 k**（HKMG）→ **改几何**（多栅 / FinFET / GAA / CFET）。

另一条直觉：栅极与漏极在“分压抢沟道”，C_ox = ε/t 是栅极的话语权。L 越短漏极耦合越强，栅极只能靠更大的 C_ox 维持控制；减薄 t 是把 C_ox 做大，high-k 是把 ε 做大。

## 2 FinFET：三面栅（22–3 nm）

### 2.1 结构

FinFET 在硅衬底上先刻出高而薄的鳍（fin），用 STI 氧化物隔离；源、漏分别位于鳍的两端，栅极横跨鳍的中段，栅介质 + 金属栅覆盖鳍的**顶面和左右两个侧壁**，形成三面栅（Intel 称 Tri-Gate）。

![平面 MOSFET、FinFET 与 GAA 纳米片结构对比](images/image.png)

*图 1　平面 MOSFET / FinFET / GAA 纳米片的结构对比（自制）*

三个要点：

- 沟道从“体硅表面”变成“薄鳍”，更容易全耗尽，栅极对沟道电荷的控制更强；

- 每根鳍的等效导电宽度约为 **W_eff ≈ 2·H_fin + W_fin**（H_fin 远大于 W_fin，工程上常近似为 2·H_fin），驱动电流靠**多鳍并联**；

- 驱动能力按“鳍数”离散变化（width quantization），模拟与低功耗设计需要专门处理，不能像平面器件那样连续调 W/L。

### 2.2 关键参数

| 参数 | 典型值（14–5 nm） | 说明 |
| --- | --- | --- |
| 鳍宽 W_fin | 5–10 nm | 决定短沟道控制；越窄栅控越好，但迁移率、变异与自热变差 |
| 鳍高 H_fin | 30–60 nm | 决定单鳍驱动电流，fin reveal 的深度 |
| fin pitch | 约 30–50 nm | 由 SADP/SAQP 与光刻决定，随节点缩小 |
| EOT | 0.8–1.0 nm | 高k 层 + 界面层的等效氧化层厚度 |
| SS | 60–75 mV/dec | 越接近 60 越好 |
| DIBL | 30–80 mV/V | 越小越好 |
| Ioff | pA/µm 量级 | 关态漏电指标 |

### 2.3 工艺要点

- **鳍形成**：SADP/SAQP 多重曝光定义 fin pitch，fin cut 切掉多余鳍，STI 填充后回刻（fin reveal）露出鳍高；

- **栅堆叠**：HKMG（HfO₂ 基高k + 金属栅），ALD 保形覆盖鳍的三个面；主流采用 gate-last / replacement metal gate；

- **掺杂与结**：鳍侧壁/顶部共形掺杂、浅结、halo/pocket 抑制 SCE；

- **应力**：SiGe 源漏、应力衬里提升迁移率；

- **难点**：鳍边缘粗糙度与宽度变异、栅与鳍侧壁的寄生电容、窄鳍自热（局部热点）。

### 2.4 历史与节点

| 时间 | 事件 |
| --- | --- |
| 1999 | UC Berkeley 胡正明、Jeff Bokor、Tsu-Jae King Liu 团队在 DARPA 资助下提出并命名 FinFET；2000 年预测可缩至 10 nm |
| 2011.5 | Intel 发布 22 nm Tri-Gate（FinFET 的 Intel 叫法） |
| 2012 | Ivy Bridge 量产，首个大规模商用 FinFET |
| 2014.11 | TSMC 16FF+ 进入风险试产 |
| 2015 | TSMC 16 nm、Samsung 14 nm FinFET 量产，成为移动主流 |
| 2019–2022 | 7 nm / 5 nm / 3 nm 继续沿用 FinFET（N7/N5/N3、SF5/SF3、Intel 3） |

## 3 GAA / NSFET：四面栅（2 nm 起）

### 3.1 为什么 FinFET 到头了

- **鳍宽缩不动**：再窄，迁移率、宽度变异与源漏电阻都恶化；

- **fin pitch 缩不动**：多重曝光逼近极限，鳍密度上不去；

- **三面栅的先天弱点**：鳍底部靠近 STI 的一侧栅控最弱，漏端电场容易从下面“钻过去”。

结果就是 SS 压不下去、DIBL 压不住、Vdd 降不下来。GAA 的答案是：**四面环绕**，让沟道没有任何一面“背对”栅极。

### 3.2 结构

沟道是 2–4 层（典型 3 层）水平堆叠的硅纳米片，每片厚 5–7 nm、宽几十 nm（可设计），片间留 10–15 nm 的缝隙让栅极金属填进去。栅介质 + 金属栅把每一片**四面**包住；两端由源漏外延把各层片“锚住”。

关键工艺顺序（与 FinFET 最大的不同）：

1. **Si/SiGe 超晶格外延**：交替生长，层数决定片数；

2. **图形化 + 刻蚀成鳍**：把超晶格做成条状；

3. **SiGe 侧向凹蚀**：横向腐蚀 SiGe，给内间隔腾位置；

4. **内间隔（inner spacer）**：填 SiN 类介质，隔离栅极与源漏；

5. **源漏外延**：两端长出重掺杂 Si:P / SiGe:B，同时锚住各层片；

6. **沟道释放（channel release）**：选择性去掉 SiGe，只留悬空 Si 片；

7. **HKMG 填充**：ALD 高k + 金属栅四面环绕；

8. 接触与互连。

其中 **channel release** 与 **inner spacer** 是 GAA 独有的难点：片要悬空但不能塌、不能粘（stiction），栅极金属还要填进 10 nm 级窄缝。

### 3.3 电学：四面栅强在哪

单片的等效沟道宽度是四面周长：

~~~
W_eff,sheet ≈ 2·(W_sheet + T_sheet) ≈ 2·W_sheet （W ≫ T）
W_eff,total = N_sheet × 2·(W_sheet + T_sheet)
~~~

相比 FinFET 的 2H + W，GAA 的栅控面积更大，而且**沟道四周都被栅极包围，漏端电场没有“背面”可钻**。反映到指标上：SS 更接近 60 mV/dec（典型 60–70）、DIBL 更低（20–50 mV/V）、特征长度 λ 更小，同样 L 下短沟道效应更弱，因此可以继续缩 L、降 Vdd。

### 3.4 关键参数

****

| 参数 | 典型值 | 说明 |
| --- | --- | --- |
| 片厚 T_sheet | 5–7 nm | 决定栅控；越薄越好，但迁移率、变异变差 |
| 片宽 W_sheet | 10–80 nm | 可连续设计，是 GAA 相对 FinFET 最大的设计自由度 |
| 片数 N_sheet | 2–4（典型 3） | 决定驱动能力，仍是离散量 |
| 片间距 | 10–15 nm | 要够栅极金属填进去，又不能让寄生电容太大 |
| 内间隔宽度 | 5–8 nm | 隔离栅与源漏，抑制寄生电容 |
| EOT | 0.7–0.9 nm | 与 FinFET 同代略优 |
| SS / DIBL | 60–70 mV/dec / 20–50 mV/V | 明显优于 FinFET |

### 3.5 优势与挑战

| 优势 | 挑战 |
| --- | --- |
| 四面栅，静电控制更好，SS/DIBL 更低 | 工艺复杂：超晶格、侧向凹蚀、内间隔、沟道释放 |
| 片宽连续可调，设计灵活 | 栅电容更大（四面栅面积大） |
| 叠片提高单位面积驱动电流 | 自热更严重（片被栅极包围，散热路径差） |
| 可继续缩 L、降 Vdd | 片厚/片宽变异、栅填充、机械稳定性 |

### 3.6 产业进展

- **三星**：2022 年 6 月 30 日率先量产 3 nm GAA（MBCFET），全球首个；

- **台积电**：N2 于 2025 年第四季度量产，首次导入 GAA 纳米片；

- **Intel**：18A 用 RibbonFET + 背面供电（PowerVia），2025 年起推进量产。

## 4 CFET：把 n/p 叠起来（1 nm 世代）

### 4.1 为什么还要 CFET

GAA 解决了栅控，但标准单元里 **nFET 和 pFET 仍然并排**，单元高度被“两行器件 + 布线”卡住。CFET（Complementary FET）把 nFET 和 pFET **垂直堆叠**，让单元面积再减约一半，目标是把单元高度从 GAA 的 5.5T / 4.5T 压到 **3T**。

### 4.2 结构

底层先做一种器件（通常是 pFET），覆盖层间介质（ILD）后，再在上方做另一种器件（nFET）；上下两层都是 GAA 纳米片。两层各有自己的栅极，通过**公共栅接触**与**公共漏接触**连成 CMOS。它不是 3D 封装，而是**单片三维集成**（monolithic 3D）。

### 4.3 工艺与难点

- **顺序集成**：底层器件 → ILD/平坦化 → 顶层沟道（键合转移或外延）→ 顶层器件；

- **热预算**：顶层工艺不能破坏底层器件的掺杂与金属栅，低温工艺是关键；

- **对准**：顶层与底层的套刻精度直接决定接触良率；

- **顶层质量**：转移/外延的硅片缺陷、厚度均匀性影响性能；

- **散热与可靠性**：上下叠放后热更难散，局部热点和老化更突出。

### 4.4 优势与现状

**优势**：单元面积减半、互连更短、布线自由度提高，配合背面供电（BSPDN）可进一步降低 IR drop。

**现状**：仍是研发阶段。imec 在 VLSI 2024 / IEDM 2024 展示了功能性 mCFET（含背面直接接触底层 pMOS 源漏）；TSMC、Intel 也展示过 CFET 原型。业界普遍把 CFET 的量产放在 **2030 年前后**，作为 1 nm 以下节点的候选。imec 的 forksheet 则被视为 FinFET 与 CFET 之间的过渡方案。

## 5 三代对比

| 维度 | FinFET | GAA / NSFET | CFET |
| --- | --- | --- | --- |
| 栅控 | 3 面 | 4 面 | 4 面 × 上下两层 |
| 沟道 | 竖立鳍 | 水平堆叠纳米片 | 上下堆叠的纳米片 |
| 宽度调节 | 只能按鳍数量化 | 片宽连续 + 片数离散 | 片宽 + 片数 + 堆叠方式 |
| 单元高度 | 6–7.5T | 5.5–4.5T | 目标 3T |
| 静电控制 | 好 | 更好 | 更好（且面积更小） |
| 单位面积驱动 | 高 | 更高 | 最高 |
| 寄生电容 | 中 | 高 | 更高 |
| 自热 | 中 | 差 | 更差 |
| 工艺难度 | 高 | 更高 | 最高 |
| 典型节点 | 22–3 nm | 2 nm 起 | 1 nm 以下（研发） |

**注意：新结构不是全面碾压。** 四面栅带来更好的静电控制，也带来更大的栅电容和更差的自热；CFET 省面积，但工艺复杂度和成本最高。是否划算，取决于 DTCO 里 PPA、可制造性与成本的综合权衡。

## 6 参数速查（FinFET vs GAA）

| 参数 | FinFET | GAA / NSFET |
| --- | --- | --- |
| 沟道厚度 | W_fin 5–10 nm | T_sheet 5–7 nm |
| 沟道宽度 | H_fin 30–60 nm | W_sheet 10–80 nm（连续可调） |
| 数量 | 1–4 根鳍 | 2–4 层片 |
| EOT | 0.8–1.0 nm | 0.7–0.9 nm |
| SS | 60–75 mV/dec | 60–70 mV/dec |
| DIBL | 30–80 mV/V | 20–50 mV/V |
| 栅电容 | 中 | 高 |
| 自热 | 中 | 更严重 |

## 7 与 high-k / 金属栅的关系

C_ox = ε/t。SiO₂ 减薄到 1.2 nm（约 4–5 个原子层）后直接隧穿漏电急剧增大，于是改用 high-k（HfO₂ 基，k ≈ 20–25），在保持 EOT ≈ 1 nm 的同时把物理厚度做厚，把隧穿压下去。但 high-k 与多晶硅栅之间存在费米能级钉扎、声子散射导致迁移率退化，必须配金属栅，即 **HKMG**——Intel 45 nm（2007）首次量产。

到了 FinFET，栅极要包住鳍的三个面；到了 GAA，要包住每一片的四个面，且片间只有 10 nm 级缝隙——**ALD 的保形性与界面质量比平面时代更关键**。CFET 的顶层器件还受热预算限制，high-k 退火与金属栅功函数调节都更难。

## 8 与 DTCO 的关系

三代器件的 DTCO 变量逐代增加：

- **FinFET**：fin pitch、鳍宽/鳍高、每器件鳍数、CPP、栅长、Vt flavor（功函数）、单元 track 高度、源漏接触与寄生；

- **GAA**：在 FinFET 的基础上多了片宽、片数、片厚、片间距、内间隔宽度，以及 5.5T / 4.5T 单元高度与背面供电；

- **CFET**：再叠加堆叠顺序（p 上 n / n 上 p）、上下层对准、顶层热预算、3T 单元、以及 SRAM 位单元的重构。

器件侧改一个参数，设计侧的单元高度、pin access、SRAM 面积都会跟着变——这正是 DTCO 要把器件与单元/版图放进同一个闭环的原因。

## 9 易错点

- FinFET 不是新材料，是**结构**；GAA、CFET 也一样；

- FinFET 是**三面**栅，GAA 是**四面**，CFET 是**上下两套四面栅**；

- GAA ≠ 纳米线：纳米线是圆形、很窄的特例，产业用的是宽片（nanosheet）；

- CFET 不是 3D 封装或 chiplet，而是**单片三维集成**；

- high-k 不是 k 越大越好：k 增大往往禁带变窄、与 Si 的势垒降低；

- “3 nm / 2 nm / 1.4 nm”是**营销节点名**，不等于栅长或任何单一物理尺寸；

- 新结构不自动省电：GAA/CFET 的栅电容和自热可能抵消部分收益；

- FinFET 没有“死”：成熟节点与成本敏感产品仍会长期使用。

## 10 参考资料

- [UC Berkeley：Radical New Intel Transistor Based on UC Berkeley’s FinFET](https://vcresearch.berkeley.edu/index%2ephp/news/radical-new-intel-transistor-based-uc-berkeleys-finfet)

- [Samsung：Samsung Begins Chip Production Using 3nm Process Technology With GAA Architecture（2022-06-30）](https://news.samsung.com/global/samsung-begins-chip-production-using-3nm-process-technology-with-gaa-architecture)

- [TSMC：16FinFET Plus 进入风险试产（2014-11-12）](https://pr.tsmc.com/schinese/news/1835)

- [Yonhap：TSMC 2nm 量产（2025-12-31）](https://www.yna.co.kr/view/AKR20251231073400009)

- [Intel：Intel Foundry Achieves Major Milestones（18A / RibbonFET / PowerVia）](https://www.intel.com/content/www/us/en/newsroom/news/intel-foundry-achieves-major-milestones.html)

- [Semiconductor Digest：Performance Boosters to Scale Monolithic CFET（imec）](https://www.semiconductor-digest.com/performance-boosters-to-scale-monolithic-cfet-across-multiple-logic-technology-nodes/)

- [EET-China：从 FinFET 到 GAA，2nm 芯片的架构切换](https://www.eet-china.com/mp/a526920.html)

- [科普中国：鳍式场效应晶体管](https://www.kepuchina.cn/article/articleinfo?ar_id=179302&business_type=100)

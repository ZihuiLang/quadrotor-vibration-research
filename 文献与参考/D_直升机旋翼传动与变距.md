# D 直升机旋翼传动与变距 —— 文献调研

> 调研日期:2026-12-14。检索途径:WebSearch(英文关键词)+ 原文核对(NASA NTRS 直链 PDF、FAA 手册章节、ERF/NLR DSpace、ERAU 开放教材、Robinson 官方 POH/维护手册、EASA TCDS 等)。本篇补齐【直升机本体的设计与工作方式】(动力、转速、桨叶、桨毂变距、传动),与《C_减振设计与直升机对比.md》衔接:C 篇讲"靠什么装置把振动降下来",本篇讲"振动是从什么样的旋翼/传动系统里产生的"。所有条目均为检索到的真实文献/一手资料;凡未能从一手来源核实的数值,均已标注"待核实"或注明推导方式。论文/报告标题保留英文原文。

---

## D1 旋翼驱动形式:动力装置与构型

### D1-1 市场与动力类型占比:涡轴占绝对主导
- **数据来源 1**:SNS Insider 行业报告《Helicopter Engines Market》(2025):涡轴发动机占直升机发动机市场 **82.36%(2025)**,混合电推进为新兴方向。https://www.snsinsider.com/reports/helicopter-engines-market-10147 (行业报告,口径为营收份额)。
- **数据来源 2**:Mordor Intelligence《Helicopter Engines Market》:涡轮(涡轴)占 **86.71%(2025)**。https://www.mordorintelligence.com/industry-reports/helicopter-engines-market
- **交叉印证**(教科书级开放教材):J. Gordon Leishman, *Introduction to Aerospace Flight Vehicles*(Embry-Riddle 开放教材,CC 授权),Helicopters 章:现代直升机普遍采用涡轴发动机(燃油耗率约 0.42 lb/shp/hr 量级,功率重量比远高于活塞),活塞机仅存于轻型教练/通航市场。https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/chapter/helicopters/
- **涡轴 vs 活塞对比**(行业科普,可作背景):Boldmethod "How The 4 Types Of Turbine Engines Work" https://www.boldmethod.com/learn-to-fly/systems/the-4-types-of-turbine-engines/ ;Sellacopter "Turbine vs Piston Helicopters"(涡轴的高温高原性能、功率重量比优势,活塞的经济性与购置成本优势)https://sellacopter.com/turbine-vs-piston-helicopter
- **涡轴型号谱系对比**(可直接下载 PDF,学生报告但数据整理自厂商手册):"Comparison of Helicopter Turboshaft Engines"(Univ. of Colorado Boulder 存档,2015),汇总 P&W Canada、Rolls-Royce、Safran、GE、Klimov 各主力涡轴型号功率/油耗。https://www.colorado.edu/faculty/kantha/sites/default/files/attached-files/16496-116619_-_tyler_clayton_-_dec_17_2015_110_pm_-_clayton_schenderlein_comparisonofhelicopterengines.pdf
- **电动**:传统直升机尚无批产的纯电型号;电动化集中在 eVTOL/多旋翼(与用户项目直接相关),Leishman 教材章节末尾指出纯电推进因电池比能量限制只对小机型/短航时可行(开放教材原文,可作为引证)。

### D1-2 典型功率谱系(自轻到重,标注核实状态)
| 机型 | 动力 | 单台功率 | 核实状态 |
|---|---|---|---|
| Robinson R22 Beta II | Lycoming O-360 活塞 | 124 hp 最大连续(104%Nr 时发动机 2652 rpm) | 一手:R22 POH + Volpe/FAA AEDT 报告 |
| Robinson R44/R66 | O-540 活塞 / RR300 涡轴 | ~225 hp / ~270 shp | 厂商公开规格级(未逐项核对 POH) |
| Bell 206 | 250-C20 涡轴 | ~317 shp | 常见规格,待核实 |
| H135/EC135 | 2× Arrius 2B2 涡轴 | ~600 shp 级/台 | 厂商手册级,待核实 |
| UH-60A | 2× T700-GE-700/701 | 主减额定 2,828 hp 最大连续(双发输入) | 一手:NASA TM(Mancini 1983 / Mitchell 1986) |
| AH-64D | 2× T700-GE-701C | ~1,890 shp/台 | 常见规格,待核实 |
| CH-47 | 2× T55-GA-714A | ~4,733 shp/台 | 常见规格,待核实 |
| Mi-26 | 2× D-136 | ~11,400 shp/台 | 常见规格,待核实(直升机功率上限代表) |

### D1-3 构型:单主旋翼+尾桨占 95% 以上
- **核心定量结论(一手教科书)**:Leishman 开放教材 Helicopters 章原文:"the single main-rotor/tail-rotor configuration has since become the most successful, **comprising over 95% of all helicopters currently in service**"。该章 Fig. 10 给出五种构型总图(单主桨+尾桨 / 纵列 tandem / 共轴 coaxial / 横列 side-by-side / 交错 synchropter)。URL 见 D1-1。
- **纵列式**:CH-47/CH-46,双旋翼均产生升力、重心范围大,但两套传动与操纵复杂(同上教材)。
- **共轴式**:Kamov 系(Ka-27/32/52)、Sikorsky X2/S-97/SB>1;尾迹干扰使悬停诱导功率比两个孤立旋翼高约 28%–41%(教材给出 κ_int=1.28–1.41 的动量理论推导与 Harrington 试验对比),换来的是扭矩自平衡与紧凑桨盘。
- **交错式(synchropter)**:Kaman K-MAX,外倾双轴反向旋转。
- **Fenestron(涵道尾桨)**:H135/H145/EC120/Tiger 等。10 叶(见 EASA TCDS);ERF 论文(Vialle & Arnaud, 1993,"of fenestron fan-in-fin tail rotor on ec 135")给出 EC135 Fenestron 桨尖速度 187 m/s(低于常规尾桨的 ~205 m/s,降噪设计)。https://dspace-erf.nlr.nl/server/api/core/bitstreams/514d4fba-0eb3-4f37-8f0b-9226768b9c5d/content
- **NOTAR(无尾桨)**:MD 520N/600N/MD Explorer。原理:尾梁内风扇 + 梁身缝隙吹气(康达效应/环量控制,提供约 60–70% 反扭矩)+ 尾部直接喷流(其余),Wikipedia NOTAR 条目与 Pilots Who Ask Why 解读。https://en.wikipedia.org/wiki/NOTAR ;SAE/VFS 论文 "Fabrication of the NOTAR Tailboom for the MD Explorer"(VFS Forum 49)。优点:安全(无外露旋转叶片)、安静;缺点:专利壁垒、操纵响应较迟缓,仅 MD 系列采用。
- **H135 型号证据(一手)**:EASA Type-Certificate Data Sheet(EC135/H135 系列):主旋翼 4 叶 bearingless;尾桨 Fenestron 10 叶;主旋翼直径 10.20 m;转速限制以百分比给出(动力 95%–104%)。https://www.easa.europa.eu/en/downloads/7943/en

**对 D1 的初步结论**:现代直升机=涡轴发动机(约 82–87% 市场份额)+ 单主旋翼+尾桨构型(现役 95% 以上);功率从轻型活塞 ~124 hp 到重型涡轴 2×11,400 shp 跨两个数量级,但**功率都必须经主减速器把上万 rpm 降到旋翼的几百 rpm**(见 D5)。Fenestron/NOTAR/共轴等是反扭矩与布局的少数派方案,不改变"发动机-减速器-旋翼"的主功率路径。

---

## D2 转速变化方式:为什么旋翼转速基本恒定(NR 恒定)

### D2-1 恒转速的设计逻辑
- **操纵原理**:Wikipedia "Helicopter rotor" 条目:绝大多数直升机在飞行中保持旋翼转速恒定,拉力/推力的调节**只靠桨距(总距)**,转速由发动机调速器(governor)或 FADEC 自动保持。https://en.wikipedia.org/wiki/Helicopter_rotor
- **为什么必须恒定**(综合 Leishman 开放教材 + FAA Helicopter Flying Handbook):
  1) **叶尖速度/前进比 μ 的约束**:μ = V∞/(ΩR),恒 ΩR 使叶尖速度固定,同时受两头限制——前行侧压缩性(激波、噪声)与后行侧失速;μ 由速度唯一决定,便于全包线管理(Leishman 教材 "Blade Flapping/Advance Ratio" 各节)。
  2) **离心刚度与挥舞稳定性**:FAA HFH 第 4 章:低转速时离心力下降、锥角与挥舞增大、结构载荷失控;高转速则超转损伤——因此转速被限制在很窄区间并由调速器伺服保持(https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch04.pdf ,FAA 直链)。
  3) **结构调频**:旋翼/机身各阶固有频率按固定激励频率(N/rev)设计避共振(与 C 文献 Reichert 1980 的"旋翼滤波器只传 nΩ、2nΩ"结论配套)——转速一变,激励频率整体漂移,所有调谐吸振器/隔振器(DAVI、LIVE、双线摆)全部失谐,这是恒 NR 对振动治理体系的**决定性**意义。
- **官方手册级理论参考(可下载 PDF)**:英国皇家空军 AP3456《Flying》Volume 12 – Helicopters(英国政府开放出版物,含旋翼动力学、转速与操纵章节)。https://assets.publishing.service.gov.uk/media/5e18b9c3ed915d3b0c0848e0/Volume_12_Helicopters.pdf
- **中文综述线索**:《重庆大学学报》"Research status of helicopter variable rotor speed technology"(SciOpen 开放获取),系统梳理变转速旋翼技术的收益(油耗、噪声)与难点(气动弹性、传动),并指出恒转速仍是现役标配。https://www.sciopen.com/article/10.11835/j.issn.1000-582X.2022.101

### D2-2 典型机型 NR 数值与频率换算(换算:转速/60=1/rev 频率;×桨叶数=N/rev)
| 机型 | 主旋翼 rpm | 1/rev (Hz) | 桨叶数 | N/rev 桨叶通过频率 (Hz) | 出处 |
|---|---|---|---|---|---|
| Robinson R22 | 104%NR≈530(529.8) | 8.83 | 2 | 17.7 | R22 POH(桨尖 698 fps@104%)、rotorcraft.info、论坛换算(发动机 2652 rpm 皮带减速);尾桨 ~3,395 rpm→56.6 Hz/113 Hz(2 叶) |
| Airbus H135/EC135 | 100%NR≈394–397(推导自桨尖速度 211 m/s、直径 10.2 m;TCDS 只给百分比) | ~6.6 | 4 | ~26.3 | ERF 论文(D. Hamel,含 EC135 桨尖 211 m/s@100%NR)+ EASA TCDS;绝对 rpm 为换算值(StackExchange 推算 ~397) |
| Sikorsky UH-60 | 258 | 4.30 | 4 | 17.2 | NASA TM-1986 传动试验报告(输出 258 rpm)、Sikorsky Archives(主减输入/输出 20,000/258 rpm)、美陆军 FlightFax 2024 |
| Boeing AH-64 | 289(284–289 两种口径,见注) | 4.82 | 4 | 19.3 | This Day in Aviation/维基(289 rpm,桨尖 726 fps);美陆军 FlightFax 特刊记 284 rpm——取用时建议写 284–289 并注明出处 |
| (参考)R22 尾桨 | ~3,395 | 56.6 | 2 | 113.2 | 同 R22 行 |
| (参考)H135 Fenestron | ~3,570(推导:桨尖 187 m/s、直径约 1 m) | ~59.5 | 10 | ~595 | Vialle 1993 ERF + TCDS;rpm 为换算值 |

一手 PDF 直链:R22 POH https://robinsonstrapistorprod.blob.core.windows.net/uploads/assets/r22_poh_1_f2700c9508.pdf ;NASA UH-60 传动试验 https://ntrs.nasa.gov/api/citations/19870000958/downloads/19870000958.pdf ;美陆军 FlightFax(尾桨专题)https://safety.army.mil/Portals/0/Documents/ON-DUTY/AVIATION/FLIGHTFAX/Standard/Special/FF-Special-Edition-03-April-2025.pdf
- **调速实现**:R22 装电动转速调速器(governor),CASA 适航指令 AWB 67-006 专门讨论 R22/R44 调速器异常(https://www.casa.gov.au/sites/default/files/2022-06/airworthiness-bulletin-67-006-robinson-r22-r44-governor-control-anomalies.pdf );涡轴机型由 FADEC 恒功率涡轮转速→经主减固定减速比锁死 NR(FAA HFH 第 4 章"发动机与传动"节)。

### D2-3 恒转速对振动特性的决定作用
- 旋翼是"旋转滤波器":只把 N/rev、2N/rev 的载荷传给机身(Reichert 1980,见 C 文献 C1-1)。NR 恒定 ⇒ **机舱振动是少数几根位置固定的纯音线谱**(如 UH-60 的 17.2 Hz、H135 的 26.3 Hz),这使调谐式减振装置(双线摆、摆式吸振器、DAVI/LIVE)与隔振器可以精确对频——直升机减振体系(DAVI 20:1–50:1、Smart Link 主动隔振 99.4%@N/rev,见 C2)全部建立在这一前提上。
- 推论(与用户项目相关):四旋翼多用变速调节拉力,激励频率随转速漂移,调谐式吸振/隔振思路难以直接移植;直升机用"恒转速+变距"把气动力激励锁定在固定谱线上,再集中治理。

### D2-4 变转速旋翼的例外情况
- **NASA 减速旋翼试验(一手)**:A. Datta, H. Yeo, T. Norman, "Experimental Investigation and Fundamental Understanding of a Slowed UH-60A Rotor in the NASA Ames 40- by 80-Foot Wind Tunnel"(全尺寸 UH-60A 旋翼在大型风洞中做 65%/40% NR、μ=0.5–1.0 高前进比试验)。NTRS 直链:https://ntrs.nasa.gov/api/citations/20110014334/downloads/20110014334.pdf ;期刊版(JAHS 2013,更完整):https://rotorcraft.arc.nasa.gov/Publications/files/Datta_Yeo_Norman_JAHS%20Apr2013.pdf
- **最优转速旋翼(专利+型号)**:Karem "Optimum Speed Rotor" 专利 US6007298A(变转速提效、省油)https://patents.google.com/patent/US6007298A/en ;工程化见于 Sikorsky X2 系(变转速刚性共轴)与 S-97 Raider(Leishman 教材 Fig. 8 明确描述 S-97 为 "variable-speed rigid coaxial main rotors + pusher propeller")。
- **传动端配套研究**:DGLR 论文 "Helicopter Configurations and Drive Train Concepts for Optimal Variable Rotor Speed"(2017,开放 PDF):https://www.dglr.de/publikationen/2017/420103.pdf ;ERF 论文 Garre 等 "Enhanced Efficiency and Flight Envelope by Variable Main Rotor Speed":https://dspace-erf.nlr.nl/server/api/core/bitstreams/d0e16584-2ffe-4712-85c3-0177afecb72c/content ;AIAA 宽速域直升机预研(指出变速收益可能被油耗代价抵消):https://arc.aiaa.org/doi/pdfplus/10.2514/1.C031526
- **旋翼机/自转旋翼机**始终是"风车状态变转速"的天然例外(Leishman 教材 autogiro 节)。

**对 D2 的初步结论**:直升机旋翼转速被调速器/FADEC 锁定在额定 NR 的百分之几带宽内,功率调节靠总距而非转速;典型 1/rev 在 4–9 Hz、4 叶机型的 N/rev 桨叶通过频率集中在 17–26 Hz。恒 NR 使直升机振动呈**固定线谱**,是整套调谐减振体系成立的前提;变转速旋翼(X2/S-97、NASA slowed rotor)是为高速/省油付出的例外,需重新解决气动弹性与调频问题。

---

## D3 桨叶设计:数量、翼型、扭转、桨尖、材料与配平

### D3-1 桨叶数量选择(2–8 叶)
- **定量依据 1(教科书)**:Leishman 教材:旋翼实度 σ 典型 0.05–0.12(至 0.15);Prandtl 叶尖损失随叶数增加而减小,"超过 4–5 叶后气动收益很小"(BEMT/叶尖损失节,Fig. 68)。
- **定量依据 2(减振视角,衔接 C 文献)**:Reichert 1980(C1-1):旋翼滤波器只传 nΩ、2nΩ 谐波,**增加桨叶数可显著降低机舱振动**——这是 4/5 叶成为中型机主流、Mi-26 用 8 叶的直接动机;代价是桨毂复杂度与重量。
- **典型机型叶数**:2 叶(R22、Bell 206 老款/跷跷板)、3 叶(CH-47 每副旋翼)、4 叶(H135、UH-60、AH-64、S-92)、5 叶(AW139、AW101)、8 叶(Mi-26)(各机型维基/厂商页,逐一待核处已标注于 D2 表同类来源)。
- 尾桨:通常 2 或 4 叶,"两种构型无特别气动优劣"(Leishman 教材 Tail Rotors 节);Fenestron 多叶(10 叶)以降低噪声、分散单叶载荷。

### D3-2 翼型族谱
- **SC 族( Sikorsky/NASA)**:W. J. Bousman, "Aerodynamic Characteristics of SC1095 and SC1094 R8 Airfoils"(NASA TM-2003-212265):UH-60A 主桨叶即 SC1095 + SC1094 R8 双翼型组合,给出升阻力矩特性。https://ntrs.nasa.gov/api/citations/20040081236/downloads/20040081236.pdf (一手,157+ 引用)
- **VR 族(Boeing Vertol)**:K. Kania, "Design of the Modern Family of Helicopter Airfoils"(2007,开放 PDF):VR12–14 族在先进旋翼翼型族中气动性能最优。https://bibliotekanauki.pl/articles/213039.pdf ;VR 族专利:US4314795A "Advanced airfoils for helicopter rotor application" https://patents.google.com/patent/US4314795A/en
- **其它族谱(机型对应,常见于上述两文的综述表)**:NACA 对称翼型(NACA 0012 等,早期/尾桨常用)、SC2110、ONERA OA 族(OA209/OA212,欧直系)、RAE 96 族、Boeing HH-02、MBB DM-H 族——**EC135 主桨叶用第三代 DM-H3 翼型**(出处:ERF 论文 D. Hamel 等,含 EC135 旋翼参数,https://dspace-erf.nlr.nl/server/api/core/bitstreams/aeee662a-2b1d-4c7b-a45c-373630b1b9b5/content )。
- **设计要点**(Leishman 教材 + Bousman):翼型需兼顾高升力(后行侧)、低阻低力矩(前行侧跨声速)、低俯仰力矩(降低变距载荷/交变载荷→直接关系振动)。

### D3-3 负扭转、锥度比与桨尖形状
- **扭转**:Leishman 教材 BEMT 节:"**线性扭转 5°–15° 最优**"——使入流均匀、卸载桨尖、降低诱导功率;悬停理想扭转是双曲线分布(教材 Fig. 61)。UH-60A 桨叶负扭转 16.4°(rotorcraft.info 机型数据页,Chegg 教材题同值)。R22 尾桨等小桨也有内置扭转。
- **锥度/尖削**:理想双曲线锥度不可制造,实用为适度尖削+根部切出(教材 Fig. 63 给出一组实用桨叶平面形状含 hyperbolic taper);经典 Harrington 共轴试验桨 3:1 尖削(教材"Validity of the Coaxial Theory"节)。
- **桨尖后掠**:教材 Fig. 86:桨尖后掠 Λ 使垂直前缘马赫数降低 cosΛ,推迟压缩性损失——这是现代桨尖后掠的理论根据。
- **BERP(英国实验旋翼计划)**:Wikipedia "BERP rotor"(桨尖前缘凹口+大后掠"桨形"桨尖,推迟叶尖失速、提高速度包线;Lynx 带 BERP 桨叶于 1986 年创 400 km/h 直升机世界纪录至今):https://en.wikipedia.org/wiki/BERP_rotor ;NASA 一手:W. T. Yeager, "Rotor Blade With a Paddle-Type Tip"(NASA TP-1997,含 BERP 桨尖气动原理与图):https://ntrs.nasa.gov/api/citations/19970018486/downloads/19970018486.pdf ;ERF 论文 "BERP IV Aerodynamics, Performance and Flight Envelope"(AW101 用):https://dspace-erf.nlr.nl/server/api/core/bitstreams/b7672bef-67a2-4766-88dc-0e2e7df0a6b8/content ;双后掠桨尖涡系研究(AIAA 2024):https://arc.aiaa.org/doi/10.2514/1.J063426

### D3-4 材料演进(木→金属→复合材料)
- **演进脉络**:木制层板(云杉翼梁+桦木层板,如早期 Bell 47/Cierva)→ 金属(钢/铝梁+铝蒙皮,1950s–70s 主流)→ 玻璃纤维/碳纤维/凯芙拉复合材料(1970s 起,1980s–90s 全面取代)。来源:Helicopter Maintenance Magazine "From Wood to Composite Materials: The Evolution of the Rotor Blade" https://helicoptermaintenancemagazine.com/article/wood-composite-materials-evolution-rotor-blade ;Bell 官方博客 "From Wood to Composites: The Evolution of Bell's Rotor Blade" https://news.bellflight.com/en-US/274250-from-wood-to-composites-the-evolution-of-bell-s-rotor-blade-technology ;MDPI Applied Sciences 2024 "Manufacturing Process of Helicopter Tail Rotor Blades from Composite"(现代桨叶=碳纤/玻纤/凯芙拉,开放获取)https://www.mdpi.com/2076-3417/14/3/972
- **一手技术报告**:M. W. Nixon, "Preliminary Structural Design of Composite Main Rotor Blades"(NASA TM-1987):复合材料桨叶在疲劳强度、损伤容限、抗腐蚀与全寿命成本上全面优于金属桨叶。https://ntrs.nasa.gov/api/citations/19870016002/downloads/19870016002.pdf
- **机型里程碑**:Bo 105=首型批产无铰旋翼+玻纤桨叶+钛桨毂(1970)(Wikipedia MBB Bo 105:https://en.wikipedia.org/wiki/MBB_Bo_105 );UH-60 桨叶为钛梁+玻纤蒙皮("four titanium/fiberglass blades",FlightFax/机型资料);现代机型(H135/H145/EC145)全复合材料桨叶(Leishman 教材 Fig. 6 用 EC-145 说明复合材料桨叶)。
- **与振动的关联**:复合材料可按频率要求铺层剪刚度(桨叶各阶频率Placement),疲劳寿命数量级提升——这是把桨叶调频避开采振频率的物质基础(与 D2-3 呼应)。

### D3-5 桨叶质量配平与动平衡工序(工厂/外场)
- **一手手册(直链 PDF)**:Robinson R66 Maintenance Manual Chapter 18 "Track and Balance"(18-10 主旋翼 track & balance 工序,与 Chadwick-Helmuth/ACES 振动分析仪配合)。https://robinsonstrapistorprod.blob.core.windows.net/uploads/assets/r66_mm_18_10f53ccb28.pdf
- **工序知识体系**(EASA B1-12g 考纲 + 行业文章):展向平衡=桨根螺栓区加/减配重片;弦向平衡=沿摆振方向"sweep"桨叶(绕摆振铰微调安装角位);track=各桨尖轨迹对齐(历史方法为旗帜/粉笔标记,现代为光电轨迹仪+加速度计矢量求解)。来源:Helicopter Maintenance Magazine "Rotor Blade Track and Balance – Past and Present" https://helicoptermaintenancemagazine.com/article/rotor-blade-track-and-balance-past-and-present ;DSS Micro "History: Helicopter rotor smoothing" http://www.dssmicro.com/theory/th_hist_rotor_smoothing.htm ;IJERT "Tracking and Dynamic Balancing of Rotor Blades" https://www.ijert.org/tracking-and-dynamic-balancing-of-rotor-blades
- **意义**:1/rev(质量不平衡)与桨间不相等是直升机低阶线谱的主要来源之一,配平/轨迹工序是外场把 1/rev 压下去的常规手段——四旋翼几乎从不做桨叶级配平,是两类飞行器振谱差异的重要工程细节。

**对 D3 的初步结论**:桨叶数在 2–8 叶之间取平衡:少叶简单但每叶载荷与振动大,多叶降振(旋翼滤波器特性)但桨毂重;现代桨叶=多翼型分段(如 UH-60 的 SC1095/SC1094R8、EC135 的 DM-H3)+ 5°–16° 负扭转 + 适度尖削 + 后掠/BERP 桨尖 + 全复合材料铺层调频;出厂和外场还有整套展向/弦向配平与轨迹工序压低 1/rev。桨叶本身已是"振动治理的第一现场"。

---

## D4 桨毂与变距设计:铰接谱系、自动倾斜器与主动变距

### D4-1 桨毂谱系(全铰接→无铰→无轴承→刚性)
- **全铰接(Fully Articulated)**:每叶三个自由度——挥舞铰(平衡升力不对称,Cierva 1923 于 C-4 自转翼机首创)、摆振铰(释放挥舞-科氏力面内载荷,1927 年 C.6C 桨根疲劳断裂事故后引入)、变距铰(桨距操纵)。Leishman 教材 "Blade Flapping / Leading & Lagging / Blade Pitch" 三节 + Fig. 19(Cierva 铰链专利图)+ Fig. 21(CH-47 全铰接桨毂实物图:挥舞铰、摆振铰、变距轴承、变距拉杆与 pitch horn)。URL 同前。代表机型:CH-47、UH-60(带弹性轴承的铰接式)、AH-64、Mi-17。
- **半刚性/跷跷板(Semirigid/Teetering)**:两叶桨共用中央挥舞铰(万向节),无独立摆振铰;代表 Bell 47/206(两叶)、Robinson R22/R44(跷跷板+锥形桨毂)。FAA HFH 第 4 章对 semirigid 有官方定义(直链见 D2-1)。
- **无铰(Hingeless)**:用桨根弹性元件取代挥舞/摆振铰。**Bo 105(1970)= 世界首型批产无铰(常称刚性)旋翼:钛桨毂+玻纤桨叶**(Wikipedia MBB Bo 105;NATO AGARD 报告 *Hingeless Rotorcraft Flight Dynamics*(AGARD-AG-197)以 Bo 105 为基准机,开放 PDF:https://publications.sto.nato.int/publications/AGARD/AGARD-AG-197/AGARD-AG-197.pdf )。后续 BK-117 等。
- **无轴承(Bearingless)**:连变距轴承也取消,用 flexbeam 弹性梁实现挥舞/摆振/变距。**H135/EC135 主旋翼即 bearingless**(EASA TCDS + Airbus 官网:https://www.airbus.com/en/products-services/helicopters/civil-helicopters/h135 )。设计文献:US Army/"Design Considerations for Bearingless Rotor Hubs"(DTIC ADA131660)https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA131660.xhtml ;MBB 专利 US4344739A "Hingeless and bearingless multiblade rotor" https://patents.google.com/patent/US4344739A/en
- **刚性旋翼(Rigid,高升力偏置共轴)**:Sikorsky ABC(Advancing Blade Concept)→ XH-59A → X2(2008, 同轴刚性+推进桨,**主动振动对消系统**源于黑鹰经验)→ S-97 Raider / SB>1 Defiant。来源:Wikipedia Sikorsky X2 https://en.wikipedia.org/wiki/Sikorsky_X2 ;Sikorsky 历史档案馆 ABC 专页 https://sikorskyarchives.com/the-high-speed-helicopter ;学术分析:Go, "Performance and Vibration Analyses of Lift-Offset Helicopters"(Wiley 2017,开放)https://onlinelibrary.wiley.com/doi/10.1155/2017/1865751
- **谱系对振动的意义**(衔接 C1):铰接旋翼靠铰链"释放"周期载荷;无铰/刚性旋翼把载荷直接传入桨毂与机身,因此**必须**配合更强的隔振/主动减振(Bo 105 时代靠桨叶吸振器,X2 时代靠主动对消)——构型谱系与减振体系(C 文献)是强耦合的。

### D4-2 自动倾斜器(Swashplate)与总距/周期变距操纵链
- **机构组成与原理**(Leishman 教材 "Main Rotor" 节,Fig. 72 Bo 105 桨毂自动倾斜器照片 + Fig. 73 原理图):自动倾斜器=**不转环**(经推杆连周期杆/总距)与**旋转环**(随主轴旋转,经变距拉杆 pitch link 连各桨叶变距臂 pitch horn),两环之间轴向轴承;总距=整个倾斜盘沿轴升降(各叶同增桨距),周期变距=倾斜盘倾斜(每转一次的正弦变距,θ(ψ)=θ0+θ1c·cosψ+θ1s·sinψ);桨叶挥舞响应滞后气动激励 90°(共振动力学),因此倾斜盘相位前置实现盘面倾斜与推力矢量控制。
- **通俗/三维动画佐证**:Wikipedia "Swashplate (aeronautics)" https://en.wikipedia.org/wiki/Swashplate_(aeronautics) ;Firgelli "Swashplate Mechanism" https://www.firgelliauto.com/blogs/mechanisms/swashplate
- **操纵链(信号流)**:驾驶杆(周期)↔ 倾斜盘倾斜;总距杆 ↔ 倾斜盘升降;脚蹬 ↔ 尾桨总距;液压作动筒驱动不转环。FAA HFH 第 4 章(Helicopter Components, Sections, and Systems)覆盖自动倾斜器安装、离合器与传动系统(FAA 直链见 D2-1)。
- **尾桨变距特点**:仅总距、无周期;常用 45° 变距-挥舞耦合(变距臂前置 45°)被动抑制挥舞(Leishman 教材 Fig. 77,SH-60J 尾桨毂照片)。

### D4-3 摆振阻尼器与主动变距(HHC/IBC)
- **摆振阻尼器**(铰接旋翼必备):液压/弹性体/液弹性,详见 C 文献 C1-3(Quaranta 2013 JGCD 鲁棒性分析)与 C1-4(Marr 等 Fluidlastic 阻尼器,AH-64/MD500 批量装机)——本篇不重复展开,仅指出:阻尼器装在摆振铰两侧桨毂上,是"旋翼本体"的一部分。
- **HHC/IBC 主动变距**:在自动倾斜器**不转环**上叠加 N±1/rev 高阶谐波(经倾斜盘转换为旋转系高阶变距)或每叶独立作动(IBC)。一手:NASA CR-4031(OH-6A HHC 飞行试验,4Ω 输入 ±0.33° 将 4/rev 座椅振动从 0.25 g 压到 0.04 g)= C 文献 C1-2(直链 https://ntrs.nasa.gov/api/citations/19870005742/downloads/19870005742.pdf );综述:ERF "Active Rotor Control for Helicopters"(045):https://dspace-erf.nlr.nl/server/api/core/bitstreams/d463f6da-f7c8-4d2f-9da8-cb7512d96869/content

**对 D4 的初步结论**:变距操纵链=总距(升降)与周期变距(倾斜)经"不转环→轴承→旋转环→变距拉杆→变距臂"传入旋转系,90° 相位滞后是旋翼控制的核心动力学;桨毂沿"全铰接→跷跷板→无铰→无轴承→刚性共轴"演化,越"刚"越需要把振动治理转移到传递路径与主动手段(与 C 文献闭环);摆振阻尼器与 HHC/IBC 分别是桨毂上的被动/主动振动治理环节。

---

## D5 传动系统:主减速器、轴系与齿轮振动

### D5-1 主减速器(Main Gearbox):减速比与齿轮级数
- **一手试验报告(直链 PDF)**:A. Mitchell, F. Oswald, H. Coe, "Testing of UH-60A Helicopter Transmission in NASA Lewis 2240-kW (3000-hp) Facility"(NASA TM-87218, 1986):UH-60A 主减速器**总减速比 81.042:1**(发动机→旋翼,无外部减速装置),输出转速 258 rpm,含尾传动输出轴;台架功率 3,000 hp 级。https://ntrs.nasa.gov/api/citations/19870000958/downloads/19870000958.pdf
- **设计综述(一手,直链 PDF)**:T. R. Mancini, "An Overview of Advancements in Helicopter Transmission Design"(NASA TM-1983):UH-60 主减传递 2,828 hp 最大连续功率,**输入 20,900 rpm、三级齿轮减速 81:1**;综述旋翼机传动先进技术(行星齿轮、分扭、润滑)。https://ntrs.nasa.gov/api/citations/19830011853/downloads/19830011853.pdf
- **功率路径**:2× T700(自由涡轮输出 ~20,900 rpm)→ 并车输入主减 → 三级减速(典型为两级常规+末级行星)→ 主旋翼 258 rpm;同时由主减侧面输出尾传动轴 → 中间减速器(换向)→ 尾减速器 → 尾桨(UH-60 尾桨 ~1,190 rpm 量级,FlightFax:尾桨叶尖 699 fps)。补充研究:NASA Lewis 传动研究总览(DTIC ADA242220,开放 PDF:https://apps.dtic.mil/sti/tr/pdf/ADA242220.pdf );齿轮齿应力实测(NASA 1987,ADS:https://ui.adsabs.harvard.edu/abs/1987ntrs.rept12802O/abstract )。
- **直升机主减的通用特征**(Mancini + Scheidler 综述):高减速比(数十到百级)、大功率密度、多路分扭、末级常为行星级;轻小型机例外——R22 为**V 带+离心离合器**直连(发动机 2652 rpm→主旋翼 530 rpm,减速比约 5:1,POH/维护资料)。

### D5-2 离合器、自由轮组件与旋翼刹车
- **FAA HFH 第 4 章**(官方教科书,直链见 D2-1)系统定义:活塞机的皮带/离心离合器(启动时渐合)、涡轴机的**自由轮组件(freewheeling unit,单向离合器)**(自转时切断发动机倒拖)、**旋翼刹车(rotor brake)**(停机后刹住旋翼/尾桨系)。HFH 第 11 章还说明尾桨由主减驱动、自转中反向传动(https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch11.pdf )。
- **R22 实例**:皮带传动+离心离合器+飞轮/自由轮(R22 POH 及维护手册;R66 MM 同体系)。

### D5-3 传动轴与中间/尾减速器
- 构成:主减→尾梁内传动轴(含悬挂轴承 hanger bearings)→中间减速器(90° 换向,如 UH-60 斜尾)→尾减速器(尾桨头)。UH-60 台架报告(NASA TM-87218)对尾输出轴与功率流有实测记录;通用结构见 Mancini 1983 综述图。
- Fenestron 机型(H135):尾传动驱动涵道风扇(约 3,570 rpm 推算值,见 D2-2 表)。

### D5-4 传动系统的振动贡献:齿轮啮合频率(GMF)
- **一手综述(与 C2-1 同源)**:Scheidler & Asnani 2016(NASA/Inter-Noise,"A review of noise and vibration control technologies for rotorcraft transmissions"):旋翼机机舱噪声的首要来源是**主减速器齿轮啮合的结构声**,齿轮啮合音线常超 100 dB;直链 https://ntrs.nasa.gov/api/citations/20160012296/downloads/20160012296.pdf
- **历史一手**:ERF 1977(Pollard 等,3rd ERF):直升机座舱噪声谱由**齿轮啮合频率及其谐波、边带**的离散音线主导。https://dspace-erf.nlr.nl/server/api/core/bitstreams/9f8a3402-21b3-4596-9885-935e83f4f6a2/content
- **机理与频谱特征**:GMF=齿数×轴转速(如输入级 20,900 rpm=348.3 Hz 轴频,若输入齿轮齿数 30,则 GMF≈10.45 kHz 量级——具体齿数以图纸为准,此处仅示意算法);行星级叠加行星通过边带;边带间隔=相应轴频。参考:ISMA2016 论文 "Experimental identification of high-frequency gear mesh vibrations in a gear transmission"(开放 PDF:https://past.isma-isaac.be/downloads/isma2016/papers/isma2016_0103.pdf );COMSOL 技术博客(啮合传递误差与时变啮合刚度)https://www.comsol.com/blogs/how-to-model-gearbox-vibration-and-noise-in-comsol-multiphysics
- **与旋翼线谱的对照**:旋翼把能量集中在 <100 Hz 的 N/rev 线;传动齿轮则贡献数百 Hz–数十 kHz 的中高频结构声/可听噪声——两者共同构成直升机振动-噪声谱的两端。

**对 D5 的初步结论**:传动系统=高减速比主减(UH-60:20,900 rpm→258 rpm,81:1,三级)+自由轮+旋翼刹车+尾轴/中间减/尾减;齿轮啮合频率及其边带是直升机中高频振动与座舱噪声的主导源(>100 dB 音线),与旋翼 N/rev 低频线谱共同定义了直升机的全谱振动图景。

---

## D6 振动谱全景:振源—频率—治理(汇总,衔接 C 文献)

把 D1–D5 与 C 文献合并成一张"直升机振动全景图":

| 振源 | 频率位置 | 量级/特征 | 治理手段(出处) |
|---|---|---|---|
| 主旋翼气动周期载荷(前行/后行不对称、BVI) | N/rev 与 2N/rev(UH-60:17.2/34.4 Hz;H135:26.3/52.6 Hz;R22:17.7/35.3 Hz) | 旋翼滤波器只传 nΩ、2nΩ(Reichert 1980,C1-1);未治理机舱 0.3–0.6 g,治理后 ~0.1 g | 桨毂铰链+摆振阻尼器(C1-3/4);摆式/双线摆吸振器(C1-1、C2-4);DAVI/LIVE 隔振(C2);HHC/IBC ±0.3° 高阶变距 0.25 g→0.04 g(C1-2) |
| 桨叶质量不平衡/桨间差异 | 1/rev(UH-60:4.3 Hz;R22:8.8 Hz) | 线谱,随不平衡量增长 | 出厂质量配平+外场 track & balance(R66 MM Ch.18,D3-5) |
| 尾桨 | 尾桨 N/rev(R22:113 Hz;常规尾桨叶尖 ~700 fps) | 高于主旋翼一个量级的线谱 | 尾桨轨迹/平衡;Fenestron 降叶尖速度降噪振(Vialle 1993,D1-3) |
| 主减速器齿轮啮合 | 数百 Hz–数十 kHz(GMF=齿数×轴频+边带) | 音线可超 100 dB,座舱结构声主导(Scheidler 2016;Pollard 1977) | 齿轮修形/隔声罩/主动撑杆降噪 11–19.5 dB(C2-1);LIVE 主减隔振(C2-3) |
| 发动机(燃气发生器/自由涡轮轴频) | 数十–数百 Hz 轴频及谐波 | 次要线谱 | 发动机隔振安装(常规做法) |
| 传动轴系(尾轴、悬挂轴承) | 轴频及其弯振模态 | 低量级 | 对中/平衡;轴系调频 |
| 尾梁/机身气动激励(尾桨/分离流) | 宽带+尾桨同步线谱 | "tail shake" | 整流/主动对消(X2 主动振动对消系统) |
| 地面共振 | 旋翼-机身耦合模态(摆振后退型) | 可能发散 | 摆振阻尼器是关键保障(Quaranta 2013,C1-3) |

**结构因果链(本篇的证据链)**:恒定 NR(D2)→ 激励频率固定为 N/rev 线谱 → 桨叶复合材料调频+桨毂铰链/阻尼器(D3、D4)在源头限幅 → 主减隔振与机体吸振器(C2)在路径衰减 → HHC/IBC 与 track & balance 作最后修正。**与四旋翼对照**:电机直驱无 81:1 齿轮系(无 GMF 高频段)、无铰链/阻尼器/自动倾斜器(周期气动载荷直接入机架)、转速普遍可变(线谱漂移,调谐式治理失效)——直升机振动谱之所以"可治理",正是因为上述每个环节都被 80 年的设计演化专门处理过;四旋翼把这些环节全部省掉,振动严重是系统性的。

---

## 附 A:可直接下载的 PDF 直链清单(共 24 条)

| # | 文献 | 直链 |
|---|---|---|
| 1 | FAA Helicopter Flying Handbook Ch.1(直升机概述/构型定义) | https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch01.pdf |
| 2 | FAA HFH Ch.2(空气动力/桨叶升力不对称) | https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch02.pdf |
| 3 | FAA HFH Ch.4(旋翼系统/自动倾斜器/传动/离合器/自由轮/旋翼刹车) | https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch04.pdf |
| 4 | FAA HFH Ch.11(自转与尾桨传动) | https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch11.pdf |
| 5 | FAA 旧版 Rotorcraft Flying Handbook 全本 | https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/faa-h-8083-21.pdf |
| 6 | Robinson R22 POH Section 1(NR/桨尖速度/发动机转速) | https://robinsonstrapistorprod.blob.core.windows.net/uploads/assets/r22_poh_1_f2700c9508.pdf |
| 7 | Robinson R66 Maintenance Manual Ch.18 Track & Balance | https://robinsonstrapistorprod.blob.core.windows.net/uploads/assets/r66_mm_18_10f53ccb28.pdf |
| 8 | 英军 AP3456 Vol.12 Helicopters(旋翼动力学教科书级) | https://assets.publishing.service.gov.uk/media/5e18b9c3ed915d3b0c0848e0/Volume_12_Helicopters.pdf |
| 9 | NASA TM-87218:UH-60A 传动台架试验(81.042:1, 258 rpm) | https://ntrs.nasa.gov/api/citations/19870000958/downloads/19870000958.pdf |
| 10 | NASA TM(Mancini 1983):直升机传动设计进展(20,900 rpm 输入,三级 81:1) | https://ntrs.nasa.gov/api/citations/19830011853/downloads/19830011853.pdf |
| 11 | NASA(Datta 等):Slowed UH-60A Rotor 风洞试验 | https://ntrs.nasa.gov/api/citations/20110014334/downloads/20110014334.pdf |
| 12 | 同上 JAHS 期刊版(2013) | https://rotorcraft.arc.nasa.gov/Publications/files/Datta_Yeo_Norman_JAHS%20Apr2013.pdf |
| 13 | NASA TM(Bousman 2003):SC1095/SC1094R8 翼型(UH-60 桨叶) | https://ntrs.nasa.gov/api/citations/20040081236/downloads/20040081236.pdf |
| 14 | NASA TP(Yeager 1997):Paddle-Type Tip(BERP 类桨尖) | https://ntrs.nasa.gov/api/citations/19970018486/downloads/19970018486.pdf |
| 15 | NASA TM(Nixon 1987):复合材料主桨叶结构设计 | https://ntrs.nasa.gov/api/citations/19870016002/downloads/19870016002.pdf |
| 16 | NASA CR-4031:OH-6A HHC 主动变距飞行试验(同 C1-2) | https://ntrs.nasa.gov/api/citations/19870005742/downloads/19870005742.pdf |
| 17 | Scheidler & Asnani 2016:旋翼机传动振动噪声控制综述(同 C2-1) | https://ntrs.nasa.gov/api/citations/20160012296/downloads/20160012296.pdf |
| 18 | AGARD-AG-197:Hingeless Rotorcraft Flight Dynamics(Bo 105) | https://publications.sto.nato.int/publications/AGARD/AGARD-AG-197/AGARD-AG-197.pdf |
| 19 | ERF(Hamel 等):EC135 旋翼参数(桨尖 211 m/s@100%NR,DM-H3 翼型) | https://dspace-erf.nlr.nl/server/api/core/bitstreams/aeee662a-2b1d-4c7b-a45c-373630b1b9b5/content |
| 20 | ERF(Vialle 1993):EC135 Fenestron(187 m/s 桨尖) | https://dspace-erf.nlr.nl/server/api/core/bitstreams/514d4fba-0eb3-4f37-8f0b-9226768b9c5d/content |
| 21 | ERF:BERP IV 气动与飞行包线 | https://dspace-erf.nlr.nl/server/api/core/bitstreams/b7672bef-67a2-4766-88dc-0e2e7df0a6b8/content |
| 22 | ERF 1977(Pollard):直升机座舱齿轮噪声谱 | https://dspace-erf.nlr.nl/server/api/core/bitstreams/9f8a3402-21b3-4596-9885-935e83f4f6a2/content |
| 23 | Kania 2007:现代直升机翼型族设计(VR12–14) | https://bibliotekanauki.pl/articles/213039.pdf |
| 24 | DGLR 2017:变转速旋翼的构型与传动概念 | https://www.dglr.de/publikationen/2017/420103.pdf |

另有开放网页版一手资料(非 PDF):ERAU/Leishman 开放教材 Helicopters 章(https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/chapter/helicopters/ ,CC 授权、支持整章导出);EASA H135 TCDS(https://www.easa.europa.eu/en/downloads/7943/en );美陆军 FlightFax 尾桨专题(https://safety.army.mil/Portals/0/Documents/ON-DUTY/AVIATION/FLIGHTFAX/Standard/Special/FF-Special-Edition-03-April-2025.pdf ,PDF);Sikorsky 档案馆 S-70A 页;NASA Lewis 传动研究(DTIC ADA242220,https://apps.dtic.mil/sti/tr/pdf/ADA242220.pdf );ISMA2016 齿轮啮合振动辨识(https://past.isma-isaac.be/downloads/isma2016/papers/isma2016_0103.pdf )。

---

## 附 B:图片素材线索汇总(供后续提取插图)

| 子问题 | 推荐插图 | 文献+图号 | URL |
|---|---|---|---|
| D1 构型 | 五种旋翼构型总图(单主桨+尾桨/纵列/共轴/横列/交错) | Leishman《Introduction to Aerospace Flight Vehicles》Helicopters 章 **Fig. 10**(网页直开,CC 授权) | https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/chapter/helicopters/ |
| D1 尾桨形式 | 常规/Fenestron/NOTAR 三种反扭矩对比图 | Aerospace Global News 三方式对比文(内嵌图) | https://aerospaceglobalnews.com/news/three-ways-helicopters-steer-while-airborne-guide |
| D1 动力 | 涡轴型号功率谱系表/图 | "Comparison of Helicopter Turboshaft Engines" PDF(附表) | https://www.colorado.edu/faculty/kantha/sites/default/files/attached-files/16496-116619_-_tyler_clayton_-_dec_17_2015_110_pm_-_clayton_schenderlein_comparisonofhelicopterengines.pdf |
| D2 恒转速 | UH-60 主减输入/输出转速数据页 | Sikorsky Archives S-70A 技术页(表格) | https://sikorskyarchives.com/home/sikorsky-product-history/helicopter-innovation-era/sikorsky-s-70a-uh-60l-black-hawk-family |
| D2 变速例外 | 减速旋翼风洞装置与叶尖涡图 | NASA Datta 等 Slowed UH-60A 报告(下载后按文中 Fig. 编号提取,装置图在试验描述节) | https://ntrs.nasa.gov/api/citations/20110014334/downloads/20110014334.pdf |
| D3 桨叶平面形状 | 一组实用桨叶平面形状(含理想双曲线锥度) | Leishman 教材 Helicopters 章 **Fig. 63** | 同上教材 URL |
| D3 翼型 | SC1095/SC1094R8 翼型外形与特性 | NASA TM-2003-212265(Bousman)文首翼型坐标图(下载后按 Fig. 1 提取) | https://ntrs.nasa.gov/api/citations/20040081236/downloads/20040081236.pdf |
| D3 桨尖 | BERP 桨尖外形;后掠桨尖压缩性原理 | NASA TP-1997(Yeager)paddle-tip 外形图;Leishman 教材 **Fig. 86** | https://ntrs.nasa.gov/api/citations/19970018486/downloads/19970018486.pdf ;教材 URL |
| D3 配平 | track & balance 工序图/平衡图表 | R66 MM Ch.18(下载后按 18-10 节图表提取) | https://robinsonstrapistorprod.blob.core.windows.net/uploads/assets/r66_mm_18_10f53ccb28.pdf |
| D4 铰接桨毂 | CH-47 全铰接桨毂实物标注图(挥舞/摆振/变距铰与变距拉杆) | Leishman 教材 **Fig. 21**;铰链专利图 **Fig. 19**;挥舞原理 **Fig. 16/17**;科氏摆振 **Fig. 18** | 同上教材 URL |
| D4 自动倾斜器 | Bo 105 桨毂自动倾斜器照片 + 旋转/不转环原理图 | Leishman 教材 **Fig. 72(照片)、Fig. 73(原理图)** | 同上教材 URL |
| D4 无铰/无轴承 | Bo 105 刚性桨毂;EC135 无轴承桨毂 | AGARD-AG-197 PDF 内 Bo 105 桨毂图(下载后提取);b-domke 旋翼头图库(EC135 节) | https://publications.sto.nato.int/publications/AGARD/AGARD-AG-197/AGARD-AG-197.pdf ;https://www.b-domke.de/AviationImages/Rotorhead.html |
| D4 尾桨变距 | 45° 变距-挥舞耦合尾桨毂照片(SH-60J) | Leishman 教材 **Fig. 77**;尾桨构型 **Fig. 76** | 同上教材 URL |
| D5 主减速器 | UH-60A 主减台架安装图/齿轮系示意图 | NASA TM-87218(下载后按文首 Fig. 提取台架图);Mancini 1983 综述内传动布置图 | https://ntrs.nasa.gov/api/citations/19870000958/downloads/19870000958.pdf ;https://ntrs.nasa.gov/api/citations/19830011853/downloads/19830011853.pdf |
| D5 传动振动 | 齿轮啮合线谱示例(频谱图) | Scheidler & Asnani 2016 综述频谱图(下载后按 Fig. 提取) | https://ntrs.nasa.gov/api/citations/20160012296/downloads/20160012296.pdf |
| D6 全景 | 本篇 D6 表格自绘;可配 C 文献 Reichert 1980 的振动量级沿革图 | — | 见 C 文献 C1-1 |

> 注:NASA/ERF 报告的具体图号需下载 PDF 后确认(上表已给出最可能位置);ERAU 教材与 R66 MM 的图号/章节号为本次核对所得。

---

**总体结论(本篇一句话版)**:直升机 = 涡轴(82–87% 市场份额)+ 单主桨尾桨(95% 现役)+ 恒 NR(典型 258–530 rpm,N/rev 17–26 Hz 固定线谱)+ 多叶复合材料调频桨叶 + 铰接/无铰/无轴承桨毂与自动倾斜器变距 + 81:1 级三级主减与齿轮系——每一个环节都同时是"功能件"与"振动治理件",这套体系正是四旋翼(电机直驱、刚性桨、变转速)所没有的振动基础设施。

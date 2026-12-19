# F 发动机(汽车/航空)与汽车底盘减振技术调研 —— 面向多旋翼无人机的可移植性分析

> 调研日期:2026-12-18。方法:WebSearch + 网页阅读器(部分 PDF 抓取失败,已标注)。
> 定量数据以一手来源(期刊/SAE/NASA/厂商技术文档)优先;查不到的明确标"未核实"。
> 对应项目链路:空气→桨叶→桨夹→电机转子→定子→电机座→机臂碳管→锁紧结构→中框连接件→中心板→臂间耦合→电池/脚架等大质量块。

---

## F1 发动机自身减振(平衡轴 / 曲轴扭转减振器 / 双质量飞轮)

### F1.1 Lanchester 平衡轴(Balance Shaft)

- **消除对象**:直列四缸机的**二阶(2nd-order)垂向往复惯性力**,频率 = 2 × 曲轴转速(2E),幅值随转速**平方增长**、随排量(行程/活塞质量)增大([Wikipedia: Balance shaft](https://en.wikipedia.org/wiki/Balance_shaft))。
- **原理**:两根带偏心质量的轴**等速反向旋转、转速 = 2 × 曲轴转速**,离心力的垂直分量叠加抵消二阶垂向力,水平分量自相消;Mitsubishi Astron 80(1975)首次"一高一低"布置以同时抵消二阶滚转力矩([Wikipedia](https://en.wikipedia.org/wiki/Balance_shaft);[AutoZine Technical School](https://www.autozine.org/technical_school/engine/Smoothness1.html))。
- **效果**:理论上可**完全抵消(complete cancellation)二阶自由惯性力**;行业惯例:排量 ≥ 约 2.0–2.2 L 的直四才需要双平衡轴,小排量靠强化缸体、液压悬置与轻活塞即可(Wikipedia 给出 2.2 L 阈值,AutoZine 给出 2.0 L,取区间)。直三/直五的一阶端-端(end-to-end)摆动用**单根 1× 转速**平衡轴消除(AutoZine)。
- **代价**:增加成本、重量与摩擦(功率损失),具体百分比**未核实**(行业常引 1–2% 级,未获一手文献)。注意:**平衡轴不减小曲轴自身承受的振动**,只削减向外传播的自由力(Wikipedia)。
- **代表文献**:[Wikipedia: Balance shaft](https://en.wikipedia.org/wiki/Balance_shaft)(含 Lanchester 1907 专利 US1163832A);[AutoZine, Engine Configuration and Smoothness](https://www.autozine.org/technical_school/engine/Smoothness1.html);[ResearchGate: Balancer Shaft Development for an In-Line 4 Cylinder High Speed Diesel Engine](https://www.researchgate.net/publication/224953255_Balancer_Shaft_Development_for_an_In-Line_4_Cylinder_High_Speed_Diesel_Engine)。

### F1.2 曲轴扭转减振器(Crankshaft Torsional Vibration Damper, TVD)

- **消除对象**:曲轴**扭转振动**各阶次(直四主阶次为 2 阶 = 点火频率)在曲轴扭振共振峰附近的放大。
- **两类结构**:
  - **橡胶/弹性体式(elastomer)**:惯性环-橡胶-轮毂黏结一体,靠橡胶**迟滞耗能**,调谐于特定阶次,窄带高效、成本低,是乘用车主流;
  - **黏性硅油式(viscous)**:自由惯性环在硅油薄膜间剪切,硅油不黏结、"充当软弹簧",提供**宽频带阻尼**,高负荷/改装及商用车柴油机常用([Vibratech TVD](https://www.vibratechtvd.com/torsional-dampers);[Fluidampr 技术文档](https://fluidampr.com/liquid-engineering-stopping-torsional-vibrations-with-fluidampr))。
- **定量效果**:共振扭角降低百分比的权威数据**未核实**(厂商宣传与文献常给 50–70% 级,未获一手表格)。
- **代表文献**:[Sezgen et al., Optimization of torsional vibration damper of cranktrain system, ScienceDirect (2021, 被引 45)](https://www.sciencedirect.com/science/article/pii/S2215098621000379);[Homik et al., Thermo-Hydrodynamic Model of a Viscous TVD, PMC (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8469732);[Vibratech TVD 厂商文档](https://www.vibratechtvd.com/torsional-dampers)。

### F1.3 双质量飞轮(Dual Mass Flywheel, DMF)与离心摆吸振器(CPVA)

- **消除对象**:发动机**点火阶次扭振**(直四为 2 阶)向变速器/传动系的传递——怠速敲齿(gear rattle)、车身轰鸣(body boom)。
- **机理与定量**(来源:[x-engineer.org: Dual Mass Flywheel](https://x-engineer.org/dual-mass-flywheel-dmf/),汇总 LuK/Valeo/Schaeffler 技术资料):
  - 飞轮拆成主/次两级质量,弧形弹簧+阻尼连接;由于变速器侧惯量增大,系统扭振**共振转速由常规离合器从动盘的 1200–2400 rpm 区下移至怠速以下**,使整个工作转速范围处于隔振区;
  - 怠速转速波动实例:标称 975 rpm 时实际在 **925–1050 rpm**(±75 rpm,采样 ≤100 ms)快速波动,可见激励强度;
  - 弹簧移向外缘+大直径后,减振能力**提升 5 倍**(LuK 数据);
  - **离心摆式吸振器(centrifugal pendulum-type absorber, CPVA)**:次级质量上装 3–4 个双摆,按点火频率调谐;摆的固有频率随转速自动变化,因而**自动跟踪变转速的阶次激励**,摆总质量仅约 **1 kg**,在低转速大扭振区效果最好(BMW 320d 实例);
  - 行星齿轮 DMF 引入**反共振(anti-resonance)**频点,对近反共振频率的激励抑制极强(ZF Sachs,商用车);Valeo LTD DMF 最大角位移 **80°**。
- **隔振率具体 %**:**未核实**([Schaeffler Symposium: The Dual Mass Flywheel](https://www.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/symposia_1/downloads_11/02_The_Dual_Mass_Flywheel~1.pdf) 有隔离度曲线,本次抓取失败)。
- **代表文献**:[x-engineer.org DMF 综述(含 LuK/Valeo 一手图)](https://x-engineer.org/dual-mass-flywheel-dmf/);[Chen et al., Matching Model of DMF and Power Transmission, MDPI Symmetry (2019)](https://www.mdpi.com/2073-8994/11/2/187);[Bourgeois, Chalmers 硕士论文 (2016)](https://publications.lib.chalmers.se/records/fulltext/238131/238131.pdf)。

### F1 初步结论

发动机领域的三条自减振路线分别对应三类激励:**平衡轴消"平移惯性力"(阶次力)、TVD 消"轴系扭振共振"、DMF/CPVA 消"阶次扭矩脉动向下游传递"**。对无人机最宝贵的思想是:(1) 用反向旋转质量抵消已知阶次的力;(2) 把共振移出工作转速范围而不是硬扛;(3) CPVA 的"固有频率随转速自动跟踪激励频率"特性天然适配无人机大转速变化场景。

---

## F2 发动机悬置系统(Engine Mount System)——隔振核心

### F2.1 橡胶悬置 vs 液阻悬置(Hydraulic Mount)

- **核心设计逻辑(频率相关刚度/阻尼)**:液阻悬置在橡胶主簧旁增加液体腔-惯性通道(inertia track)-解耦膜(decoupler):
  - **低频大振幅**(发动机 shake、怠速、换挡冲击,典型 <30 Hz):液体经惯性通道往复流动,通道内液柱共振产生**大阻尼+大动刚度**,抑制共振峰;
  - **高频小振幅**(怠速噪声、高阶不平衡力,典型 >100 Hz):解耦膜动作短路惯性通道,液体不流动,悬置表现为**低刚度低阻尼的纯橡胶特性**,保证高频隔振([Marzbani, Jazar & Fenton, Hydraulic engine mounts: a survey, J. Vibration and Control (2012)](https://journals.sagepub.com/doi/10.1177/1077546312456724);[Brach, SAE 931321](https://www.brachengineering.com/content/publications/SAE-931321-Brach-Engineering.pdf);[Truong et al., JSV (2010)](https://www.sciencedirect.com/science/article/abs/pii/S0022460X09007391))。
- **效果**:固有矛盾"低频要大阻尼/高频要低刚度"正是液阻悬置存在的理由;具体隔振率 % 因机型而异,**未核实**(survey 论文与 SAE 931321 PDF 内有动刚度-频率曲线,本次 PDF 抓取受限)。

### F2.2 悬置解耦 / 能量法优化(Energy Decoupling Optimization)

- **方法**:动力总成视为 6 自由度刚体,支承在 3–4 个悬置上;以各模态**动能分布比例(解耦率)**为目标函数,优化悬置的三向刚度、安装位置与角度,使各阶模态尽量解耦、模态频率避开主激励(怠速点火频率等),并以传递到车身的力/传递率为次级目标。
- **代表文献**:[Zhou et al., Optimization Design and Performance Analysis of Vehicle Powertrain Mounting Systems, Chinese J. Mech. Eng. (2018)](https://link.springer.com/article/10.1186/s10033-018-0237-2);[SAE 2025-01-8650, A Comparative Study of Optimization Algorithms for 6DOF Design of EV Powertrain Mounting Systems](https://www.sae.org/papers/a-comparative-study-optimization-algorithms-6dof-design-electric-vehicle-powertrain-mounting-systems-2025-01-8650);[Hazra, IOP J. Phys. Conf. Ser. (2022)](https://iopscience.iop.org/article/10.1088/1742-6596/2198/1/012014/pdf);[Fang et al., MDPI WEVC (2025)](https://www.mdpi.com/2032-6653/16/3/131)。

### F2.3 半主动与主动悬置

- **半主动(开关式/可控液阻)**:用可控旁通或磁流变(MR)液体实时改变惯性通道特性,在"大阻尼模式"与"低刚度模式"间切换([Truong et al., JSV (2010)](https://www.sciencedirect.com/science/article/abs/pii/S0022460X09007391);[MDPI Actuators (2025): Semi-Active Control of MRE engine mount](https://www.mdpi.com/2076-0825/15/11/602))。
- **主动悬置**:执行器直接产生反相力。量产案例:**Honda ACM(Active Control Engine Mount)**,28 V 电磁执行器悬置,专用于 V6 变缸管理(VCM)启闭时的窄带振动抵消([Honda Info Center](https://www.hondainfocenter.com/Shared-Technologies/Refinements/Advanced-Engine-Mounts));**Vibracoustic Active Hydro Motor Mount**(主动液压悬置,执行器经液压耦合输出补偿位移,[厂商页](https://vibracoustic.com/en/product/active-hydro-motor-mounts));研究案例:磁致伸缩主动悬置,宽频隔振+位移控制([Si et al., Chinese J. Mech. Eng. (2022)](https://cjme.springeropen.com/articles/10.1186/s10033-022-00820-2))。
- **定量**:dB 级隔振增益与重量代价**未核实**(本田技术资料未公开完整数据)。

### F2 初步结论

悬置系统的三条普适原则可直接教给无人机结构设计:(1) **隔振元件必须频率相关**——低频段保"稳"(阻尼抑制共振),高频段保"隔"(低刚度),单一橡胶垫两头不可兼得;(2) **先做 6 自由度解耦设计再选垫**——刚度主轴方向与安装位置是零成本的设计变量;(3) 主动化只在窄带、确定性激励(变缸/固定阶次)上划算,宽带问题仍靠被动设计。

---

## F3 汽车底盘/相关部件(液压衬套 / 副车架 / 磁流变悬架 / 传动轴动平衡)

### F3.1 液压衬套(Hydraulic Bushing)

- 橡胶-金属衬套内充液(乙二醇/油),**主簧橡胶刚度 + 液腔体积刚度**共同构成动刚度,带惯性通道的型号呈明显频率相关动刚度(低频高阻尼、高频动刚度回落),用于控制臂、副车架连杆,在**宽频段提供大阻尼**用于低频路面激励控制([Wu et al., MDPI Actuators (2025)](https://www.mdpi.com/2076-0825/14/1/28);[IOP J. Phys. Conf. Ser. (2024)](https://iopscience.iop.org/article/10.1088/1742-6596/2528/1/012020/pdf);[ResearchGate: 控制臂液压衬套动态性能实验](https://www.researchgate.net/publication/290712587_Experiment_and_calculation_methods_for_analyzing_dynamic_performances_of_hydraulic_bushings_used_in_control_arms_of_a_suspension);[Vibracoustic Hydro Bushings](https://vibracoustic.com/en/product/hydro-bushings))。比液阻悬置结构简单(无解耦膜),是"液阻技术的轻量版"。

### F3.2 副车架(Subframe)隔振思路

- 副车架作为车身与悬架/动力总成之间的**中间质量-弹性层(二级隔振)**:先隔离一层再到车身,并切断结构传声路径。本次未命中定量文献,隔振量(常引数 dB 级)与分层刚度比设计准则**未核实**——作为设计思想移植,数值待补。

### F3.3 磁流变半主动悬架(MagneRide 类)

- 单筒阻尼器内充磁流变液(铁磁颗粒+合成烃油),活塞内电磁线圈改变流体表观黏度,**无机械阀、无易磨损运动件**,电流变化→阻尼力"瞬时"变化;Gen3 采用双线圈反绕消除涡流引起的卸磁延迟([Wikipedia: MagneRide](https://en.wikipedia.org/wiki/MagneRide);BWI Group)。MR 流体本身响应时间为 **ms 量级(常引 <10 ms)**,具体数值 Wikipedia 未给出,**未核实**。量产装车: Cadillac/Corvette/Ferrari/Audi 等。
- 对无人机更相关的轻量形态是**磁流变弹性体(MRE)**:隔振垫刚度可电调而无液体密封问题(见 F2.3 MDPI 论文)。

### F3.4 传动轴动平衡工艺(Driveline Balancing)

- 依据平衡品质等级 G(ISO 21940, 旧 ISO 1940-1):许用剩余不平衡 U_per = 9549 × G × m / n(g·mm,G 单位 mm/s,m 转子质量 kg,n 转速 rpm)。汽车传动轴常用 **G16–G40**、精细平衡 G6.3 级(行业通识,本次未检索到一手工艺文献,**未核实**)。工艺要点:整机(带万向节)平衡、两级修正面、剩余不平衡验收。

### F3 初步结论

底盘件的启示集中在"接口元件":**频率相关衬套(液衬)是液阻悬置的低成本简化版,适合批量接口;二级隔振(副车架)证明"再隔一层永远比单层硬扛有效";MR/MRE 提供不动的代价换可调的刚度;动平衡的 G 等级体系给了无人机桨/电机转子一个现成的验收语言**。

---

## F4 直升机/涡桨飞机发动机-机身隔振补充案例

### F4.1 螺旋桨同步调谐(Synchrophasing)

- **原理**:双发涡桨客机/运输机调节两副螺旋桨的**相对相位角**,使两路桨叶通过频率(BPF)声/振激励在舱内特定位置反相叠加而抵消,可显著降低舱内音调噪声与振动。
- **代表文献**:[Blunt & Rebbechi, An investigation into active synchrophasing for cabin noise and vibration](https://www.semanticscholar.org/paper/An-investigation-into-active-synchrophasing-for-and-Blunt-Rebbechi/95ebd5b01d8343b716306eeaeee99b19eab351f3);[Lafuente (DLR), Dynamic Propeller Noise Reduction using Synchrophasing Control Based on an Extremum-Seeking Algorithm](https://elib.dlr.de/216442/1/Adrian%20Parra%20Lafuente_Dynamic%20Propeller%20Noise%20Reduction%20Using%20Synchrophasing%20Control%20Based%20on%20an%20Extremum-Seeking%20Algorithm.pdf)(极值搜索在线寻优最优相位);[Joseph, Propeller tonal noise reductions through synchrophasing, JSV (2025)](https://www.sciencedirect.com/science/article/abs/pii/S0022460X25001841);[自适应同步调谐专利 WO1995022488A1](https://patents.google.com/patent/WO1995022488A1/en)。
- **定量**:dB 级降噪量**未核实**(DLR PDF 本次抓取失败;文献常引 5–10 dB 量级,未证实)。

### F4.2 直升机机身/发动机隔振与主动控制

- **高阶变距控制(HHC)**:周期桨距叠加高阶谐波,削减桨毂传递的振动([NASA NTRS: Higher Harmonic Control Analysis for Vibration Reduction of Helicopter (1994)](https://ntrs.nasa.gov/api/citations/19950008005/downloads/19950008005.pdf))。
- **主动舱内减振**:[Hoffmann et al., Active Cabin Vibration Reduction for "Jet-Smooth" Helicopters, ERF (2009)](https://dspace-erf.nlr.nl/server/api/core/bitstreams/fe9ae984-80f5-41d6-a1e6-c0188e49b9bc/content);商用产品如 [Parker Lord AVCS 主动振动控制系统](https://www.parker.com/us/en/divisions/noise-vibration-and-harshness-division/solutions/active-vibration-control-systems.html)(作动器置于机身,窄带抵消 N/rev 振动)。
- **DAVI(动反共振隔振器)**:直升机桨舱-机身经典方案,本次检索未直接命中一手文献,**未核实,待补检索**。

### F4 初步结论

航空案例给出两个汽车没有的思想:**(1) 相位也是自由度**——不改结构、不加质量,只调多激励源之间的相位就能让它们在关键位置互相抵消;(2) 对确定性阶次激励(N/rev),窄带主动控制性价比极高。两者都强烈依赖"每片桨叶/每根轴的相位可测可控"。

---

## F5 可移植性映射表(核心交付)

| # | 源技术 | 消除的振动 | 定量效果(来源) | → 四旋翼链路环节 | 移植约束(尺寸/重量/带宽) | 现成类比 |
|---|---|---|---|---|---|---|
| 1 | Lanchester 平衡轴(双轴 2×转速反向) | 直四二阶垂向惯性力(2E) | 理论完全抵消;≥2.0–2.2 L 才需要(Wikipedia/AutoZine) | 桨叶-桨夹环节的**质量/气动不平衡 1P 力**;共轴/对转桨的力抵消设计 | 无人机无二阶往复力,不引旋转轴;思想移植为"反向/对称布置抵消+把不平衡消灭在源头":桨静/动平衡至克·毫米级 | 桨动平衡贴片 ≈ 零成本版平衡轴;对转桨自动抵消反扭矩 |
| 2 | 曲轴 TVD(橡胶调谐/硅油宽频) | 轴系扭振共振峰 | 未核实(常引共振扭角降 50–70%) | 电机转子-桨夹**扭转共振**(电调扭矩纹波激励,频率=电角频率及其谐波) | 微型惯性环 Ø10–20 mm、<3 g;橡胶式带宽窄(±10% 调谐频率),硅油式宽频但难小型化 | 桨夹内嵌橡胶环调谐吸振器 |
| 3 | DMF 双质量+弧簧 | 点火阶次扭矩脉动向下游传递 | 共振转速从 1200–2400 rpm 移到怠速以下(x-engineer/LuK) | 电机定子-电机座之前的**扭矩波动传递路径**;电调换向纹波→桨→桨夹→轴系 | 无人机扭矩脉动频谱高(Hz–kHz),弧簧式不可行;只能取"低刚度扭联轴"思想:桨夹-轴间 1° 内预载弹性元件 | 桨夹弹性销/柔性联轴 ≈ 微型 DMF 思想 |
| 4 | **CPVA 离心摆吸振器** | 变转速下的阶次激励(跟踪点火频率) | 摆总重约 1 kg 即显著消除低转速扭振;频率随转速自动跟踪(x-engineer/LuK/BMW 320d) | **桨毂环节**:抵消叶片通过频率(1P×叶片数,如 2 叶桨=2P)激励 | 缩尺到克级摆质量;要求桨毂空间允许摆动、离心场自供能(无需供电);带宽=全程转速自适应——**天然适合无人机变速悬停/巡航** | 桨毂离心摆(UAV-scale CPVA),研究空白、创新性高 |
| 5 | **液阻悬置(惯性通道+解耦膜)** | 低频 shake(大阻尼)+ 高频隔离(低刚度) | 频率相关动刚度/阻尼(Marzbani survey;SAE 931321);% 未核实 | **电机座-机臂环节**(项目链路核心隔振界面):低频(<30 Hz)姿态/油门瞬态要阻尼,高频(电机电磁力、轴承噪声 200 Hz–2 kHz)要软 | 小型化难点:硅油密封+微流道;目标 <10 g/电机座;高频隔振要求悬置系统固有频率 < 激励频率/√2,即电机座垫固有频率需 <100 Hz 量级(对 200–400 Hz 主激励) | 小型 LIVE/微液阻垫(liquid-inclusive vibration eliminator) |
| 6 | 液压衬套(简化液阻) | 低频大振幅路噪,宽频阻尼 | 频率相关动刚度(MDPI Actuators 2025) | **中框连接件/锁紧结构**:臂-中心板接口加阻尼 | 充液衬套缩尺到 5–20 g;乙二醇防冻、免维护 | 臂根液压衬套式锁紧垫 |
| 7 | 能量法 6DOF 解耦优化 | 模态耦合放大传递 | 解耦率作目标函数,方法成熟(Zhou 2018;SAE 2025-01-8650) | **电机+机臂+中心板整链路**:布置电机座三向刚度主轴、选择安装角,使臂垂向/水平/扭转模态解耦,避开桨 1P | 零重量成本、纯设计方法,**优先落地**;需模态测试/有限元支撑 | 无人机版悬置解耦设计流程 |
| 8 | 主动悬置(Honda ACM 28 V) | 窄带确定性阶次(VCM 变缸) | 宽频隔振+位移控制(CJME 2022);dB 未核实 | **电机座或中心板上的音圈/压电主动垫**:抵消固定转速下的桨 BPF 窄带线谱 | 执行器 5–30 g、驱动 mW–W 级;只对稳态线谱有效,变速工况需扫频跟踪 | 无人机主动悬置(音圈+自适应前馈) |
| 9 | MagneRide / MRE | 可调阻尼/刚度 | 响应 ms 级(常引,未核实) | 长期方向:电机座 MRE 可调刚度垫(起飞/巡航两模式) | MR 液体方案过重;MRE 无密封问题,克级可行 | MRE 电机隔振垫(研究级) |
| 10 | 传动轴 G 级动平衡(ISO 21940) | 剩余不平衡离心力 | U_per=9549·G·m/n;传动轴 G16–G40(未核实) | **电机转子+桨整体动平衡验收**:按 5000 rpm、转子+桨 50 g 折算 G6.3 → U_per≈6 g·mm(计算示例) | 需动平衡机或简易摆架;工艺零重量代价 | 电机厂转子平衡+装机后整桨平衡 |
| 11 | **Synchrophasing 同步调谐** | 多桨 BPF 声/振在机身的叠加 | 机理明确, dB 未核实(JSV 2025;DLR 极值搜索) | **多旋翼四桨相位协调**:电调转速同步+桨相位反馈,锁定相邻桨叶方位角相位差,使各桨 1P/BPF 力在中心板/IMU 位置反相抵消 | 需每电机加磁编码器(数克);算法=DLR 极值搜索直接移植;对 1P 力(不平衡)和桨-桨气动干涉均有效 | 多旋翼"桨相位同步控制",研究空白 |
| 12 | 直升机 HHC / AVCS | N/rev 桨毂振动 | NASA HHC 分析;Parker Lord 商用 | 固定桨距多旋翼**不适用**(HHC 需变距机构);AVCS 思想并入 #8 | — | 仅变距桨/复合构型参考 |
| 13 | 副车架二级隔振 | 路面/动力总成激励传车身 | 未核实 | **电池/脚架等大质量块软安装于中心板**,形成二级质量-弹簧隔振层,同时当作阻尼质量 | 电池软垫 2–10 g;需兼顾撞机刚度;分层刚度比设计准则待查 | 电池仓硅胶垫+质量调谐 |

**优先级建议**(按 性价比 = 效果/代价 粗排):#7 能量法解耦设计(零成本)> #10 整桨动平衡验收 > #13 大质量块软安装 > #5 小型液阻/橡胶组合电机座 > #4 桨毂 CPVA(创新)> #11 桨相位同步(创新)> #6/#8/#9。

### F5 初步结论

发动机与汽车工业把"减振"拆成了与项目链路完全同构的三层:**源头平衡(平衡轴↔桨/转子动平衡)、路径解耦(DMF/TVD↔桨夹与轴系柔性、电机座隔振)、终端管理与主动抵消(悬置优化/ACM/同步调谐↔解耦设计/主动垫/桨相位协调)**。其中液阻悬置的"低频阻尼、高频隔振"双频段逻辑、CPVA 的转速自适应调谐、以及 synchrophasing 的"相位即自由度",是文献中最值得向多旋翼移植而目前研究空白最大的三项。

---

## 图片素材线索表

| 图 | 来源(文献/页面) | 内容与用途 |
|---|---|---|
| Lanchester 1907 专利原图 | [Wikipedia: Balance shaft](https://en.wikipedia.org/wiki/Balance_shaft) 页内 "Lanchester patent harmonic balancer" 图 | 平衡轴原理鼻祖图,讲"反向质量抵消阶次力"时引用 |
| 直四 vs 水平对置二阶力示意 | [AutoZine Smoothness1](https://www.autozine.org/technical_school/engine/Smoothness1.html) Image 5 及对比图 | 直观解释二阶惯性力来源,类比桨叶不对称 |
| 常规飞轮 vs DMF 扭振传递对比 | [x-engineer.org DMF](https://x-engineer.org/dual-mass-flywheel-dmf/) Image 13/14(LuK 原图) | **最核心**:展示"共振峰下移出工作转速范围"的隔振思想,可直接类比电机座设计目标 |
| DMF 剖面图 | 同上 Image 9/10(LuK) | 弧簧+双质量结构讲解 |
| 离心摆吸振器 CPVA | 同上 Image 50/51(LuK/BMW) | 转速自适应吸振器移植方案的依据图 |
| 液阻悬置动刚度-频率曲线 | [SAE 931321 PDF](https://www.brachengineering.com/content/publications/SAE-931321-Brach-Engineering.pdf)、[Marzbani survey](https://journals.sagepub.com/doi/10.1177/1077546312456724) | 频率相关刚度/阻尼"双频段"设计的定量证据(本次 PDF 抓取失败,线索保留) |
| 黏性 TVD 剖面 | [Vibratech](https://www.vibratechtvd.com/torsional-dampers) / [Fluidampr](https://fluidampr.com/liquid-engineering-stopping-torsional-vibrations-with-fluidampr) | 惯性环-硅油剪切结构 |
| Honda ACM 系统图 | [Honda Info Center](https://www.hondainfocenter.com/Shared-Technologies/Refinements/Advanced-Engine-Mounts) | 量产主动悬置案例 |
| Vibracoustic Hydro Bushing 结构图 | [厂商页](https://vibracoustic.com/en/product/hydro-bushings) | 液压衬套小型化参考 |
| Synchrophasing 相位-降噪等高线 | [DLR Lafuente PDF](https://elib.dlr.de/216442/1/Adrian%20Parra%20Lafuente_Dynamic%20Propeller%20Noise%20Reduction%20Using%20Synchrophasing%20Control%20Based%20on%20an%20Extremum-Seeking%20Algorithm.pdf)(抓取失败,线索保留) | 多源相位抵消证据,支撑"桨相位同步"方案 |
| 直升机 HHC/AVCS | [NASA NTRS 19950008005](https://ntrs.nasa.gov/api/citations/19950008005/downloads/19950008005.pdf)、[ERF 2009](https://dspace-erf.nlr.nl/server/api/core/bitstreams/fe9ae984-80f5-41d6-a1e6-c0188e49b9bc/content) | 航空主动控制对比素材 |

> 检索局限说明:本轮共执行约 12 次有效检索(搜索+网页抓取),部分 PDF(Schaeffler DMF、DLR synchrophasing、SAE 931321)因抓取工具限制未能读入正文,相应定量数据已标"未核实";后续可用浏览器直接下载这些 PDF 补齐曲线数据。DAVI(直升机动反共振隔振器)一手文献未命中,建议补检 "rotortcraft DAVI dynamic antiresonant vibration isolator"。

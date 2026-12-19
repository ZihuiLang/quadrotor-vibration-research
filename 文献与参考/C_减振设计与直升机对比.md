# C 减振设计与直升机对比 —— 文献调研

> 调研日期:2026-12-13。检索途径:WebSearch(英文关键词)+ 原文核对(NASA NTRS、MDPI、ISMA 会议论文 PDF、ERF/NLR DSpace 等一手来源)。
> 主题范围:直升机靠什么把振动降下来(源头减振 C1、传递路径隔振 C2)、多旋翼现有的减振措施(C3)、两类飞行器振动水平对比(C4)、多旋翼缺少的系统性减振环节与开放问题(C5)。
> 所有条目均为检索到的真实文献;凡未能找到一手文献支撑的说法,均已明确标注。论文标题保留英文原文。

---

## C1 直升机旋翼系统的源头减振:铰链释放周期载荷、桨毂/桨叶阻尼器与主动桨叶控制

### C1-1 Helicopter Vibration Control – A Survey
- **作者/年份/出处**:G. Reichert(Messerschmitt-Bölkow-Blohm),1980, Sixth European Rotorcraft and Powered Lift Aircraft Forum (ERF), Paper No. 10, Bristol。
- **链接**:https://dspace-erf.nlr.nl/server/api/core/bitstreams/cc07eefd-bebe-41b1-accc-ea2d6d905179/content
- **核心发现**:直升机旋翼在前行飞中因非均匀来流产生周期气动力,旋翼作为"滤波器"只把 nΩ、2nΩ(n 为桨叶数)的载荷传给机身,因此增大桨叶数可显著降低机舱振动。桨叶离心摆式吸振器(如 BO 105 的 3Ω 挥舞摆)可将传至机身的 4Ω 滚转力矩降到约 1/3,机舱振动同步下降;Sikorsky 的双线摆(bifilar)桨毂吸振器对水平旋翼激振力有类似效果。综述指出 25 年间机舱振动从 0.3–0.6 g 降到约 0.1 g,再往下需要 HHC(高阶谐波控制)等"主动"手段。本文是直升机减振体系(结构调频 + 吸振器 + 隔振 + 主动控制)最经典的总览。

### C1-2 Application of Higher Harmonic Blade Feathering on the OH-6A Helicopter for Vibration Reduction
- **作者/年份/出处**:F. K. Straub, E. V. Byrns, Jr.(McDonnell Douglas),1986,NASA Contractor Report CR-4031。
- **链接**:https://ntrs.nasa.gov/api/citations/19870005742/downloads/19870005742.pdf
- **核心发现**:OH-6A(全铰接式旋翼,挥舞铰偏置 5.5 in、摆振铰偏置 16.19 in)装机 HHC 飞行试验:在不动环上叠加 4Ω 自动倾斜盘输入(转换为旋转系 3Ω/4Ω/5Ω 变距,幅值仅 ±0.33°),60 节开环即将飞行员座椅 4Ω 垂向振动从 0.25 g 降到 0.04 g、横向从 0.12 g 降到 0.02 g;1984 年闭环算法在全速度范围把垂向 4Ω 维持在约 0.05 g(基线随速度升至 0.4–0.5 g)。系统重 158 lb、耗功 3–5 hp,桨叶载荷仍在设计包线内。报告还记载 OH-6A 原装 3Ω/5Ω 桨叶摆式吸振器(为试验而拆除),佐证"摆式吸振器+铰接旋翼+主动变距"是直升机源头减振的三件套。

### C1-3 Lead-Lag Damper Robustness Analysis for Helicopter Ground Resonance
- **作者/年份/出处**:G. Quaranta, V. Muscarello, P. Masarati(米兰理工),2013,Journal of Guidance, Control, and Dynamics, 36(4): 1150–1161。
- **DOI**:10.2514/1.57188
- **核心发现**:针对摆振铰阻尼器(lead-lag damper)对直升机"地面共振/空中共振"气动弹性稳定性的作用做参数不确定性下的鲁棒性分析,说明液压/弹性体(elastomeric)摆振阻尼器提供的面内阻尼是铰接旋翼稳定运行的必要环节:阻尼不足或参数漂移会直接导致旋翼-机身耦合模态失稳。该文定量刻画了阻尼器特性不确定域与稳定裕度的关系,是"桨毂阻尼器机理与效果"方向的代表性期刊论文。

### C1-4 Development of a Multi-State Fluidlastic Lead-Lag Damper
- **作者/出处**:C. Marr 等,European Rotorcraft Forum 论文(荷兰 NLR DSpace 存档)。
- **链接**:https://dspace-erf.nlr.nl/server/api/core/bitstreams/200dd681-64c5-45f9-baef-485f002ab230/content
- **核心发现**:介绍多状态 Fluidlastic(液弹性)摆振阻尼器的研制:在弹性体剪切的基础上叠加液体惯性通道,兼顾高阻尼与温度稳定性;指出纯弹性体摆振阻尼器已批量用于 AH-64 Apache、MD500 等机型,以抑制摆振面内载荷并保障地面/空中共振裕度。(注:ERF 会议论文,原文页面未标注出版年份,引用时请以 DSpace 页面元数据为准。)

**对该子问题的初步结论**:直升机在振源端就布置了成套的"载荷释放与耗散"机制——全铰接旋翼用挥舞/摆振铰让周期气动力不直接传入桨毂,摆振阻尼器(液压/弹性体/液弹性)耗散面内载荷并保证共振稳定性,桨叶/桨毂摆式吸振器可把特定谐波(如 4Ω)传载降至 1/3 左右;更进一步的 HHC/IBC 用 ±0.3° 量级的高阶变距把座椅振动再降一个量级(0.25 g→0.04 g)。多旋翼的刚性桨叶+刚性电机直连结构完全没有这些环节。

---

## C2 直升机传递路径隔振:旋翼/主减速器-机身接口的各类隔振装置

### C2-1 A review of noise and vibration control technologies for rotorcraft transmissions
- **作者/年份/出处**:J. J. Scheidler, V. M. Asnani(NASA Glenn),2016,Inter-Noise 2016 会议论文(NASA NTRS 编号 20160012296)。
- **链接**:https://ntrs.nasa.gov/api/citations/20160012296/downloads/20160012296.pdf
- **核心发现**:系统综述旋翼机传动系统减振降噪的"成熟+新兴"技术,含大量定量效果:DAVI(动力反共振隔振器)机械放大比 5:1–10:1;LIVE(液体惯性消振器)以液压放大实现 20:1–50:1,已批量装机 Bell 427/429/430、Agusta A109E、EC135/H135;Smart Link 主动 LIVE 在 N/rev 频点实测隔振 99.4%(44 dB)、N/rev±15.5% 频带内 90%(20 dB),功耗 135–215 W;主动齿轮舱撑杆飞行试验降噪 11–19.5 dB。综述还给出装机状态与关键技术挑战(TRL、重量代价、可改装性)一览表,是 C2 最好的一站式锚点文献。

### C2-2 Dynamic antiresonant vibration isolator(DAVI 原始专利)
- **作者/年份/出处**:W. Flannelly(Kaman Aircraft),1967,US Patent 3,322,379。
- **链接**:https://patents.google.com/patent/US3322379A/en
- **核心发现**:DAVI 原始专利:在常规弹簧上并联一个经杠杆/轴承放大的调谐质量,使力传递率在目标频率处出现"反共振"零点(理论上 100% 隔离),且反共振频率不随被隔振物体质量变化、静态位移小。后续 NASA 报告(Bartlett, 1974, "Application of antiresonance theory to helicopters", https://ntrs.nasa.gov/citations/19740026386)与 Bell UH-1、MBB BO 105、Boeing UTTAS 原型机的旋翼整体隔振飞行试验验证了该原理(Reichert 1980 综述记载)。相关节点梁(nodal beam)方案见 Bell 专利 US3945628A "Nodal Beam Inertial Flexure"(https://patents.google.com/patent/US3945628A/en)。

### C2-3 LIVE – Liquid Inertia Vibration Eliminator
- **作者/年份/出处**:D. R. Halwes,1980,Proc. AHS 36th Annual Forum(经 Scheidler & Asnani 2016 综述文献列表核实)。
- **核心发现**:提出用"液压摆"(液柱惯性)替代 DAVI 的机械摆,把放大比从 5:1–10:1 提高到 20:1–50:1,并大幅减少轴承与机构复杂度;该技术谱系(含其改型)后来成为 Bell 427/429/430、A109E、EC135/H135 等机型主减速器隔振的批量装机方案。后续改进型专利(US6431530B1,垂直液柱惯性隔振器)报告消除约 94% 的 pylon 振动传递(https://patents.google.com/patent/US6431530B1/en)。近期中文期刊综述见《西北工业大学学报》2026 年动态反共振隔振研究进展(https://www.jnwpu.org/articles/jnwpu/full_html/2026/03/jnwpu2026443p443/jnwpu2026443p443.html)。

### C2-4 Constant frequency bifilar vibration absorber(双线摆吸振器专利)
- **作者/年份/出处**:W. E. Paul(Sikorsky),1980,US Patent 4,218,187。
- **链接**:https://patents.google.com/patent/US4218187A/en
- **核心发现**:双线摆(bifilar)吸振器专利:质量块经双滚道约束,摆动恢复力由离心力提供,因而自调谐于转速倍频,用于抵消桨毂水平交变剪力(Reichert 1980 记载 Sikorsky 多型直升机采用,5 桨叶旋翼加装后桨毂激振显著下降)。双线摆本质是离心摆吸振器(CPVA)在直升机上的构型,其调谐理论可参考 Shi et al., "Tuning of centrifugal pendulum vibration absorbers for translational and rotational vibration reduction", Mechanism and Machine Theory, 2013(https://www.sciencedirect.com/science/article/abs/pii/S0094114X13000621)。

### C2-5 Semi-Active Magnetorheological Helicopter Crew Seat Suspension for Vibration Isolation
- **作者/年份/出处**:G. J. Hiemenz, W. Hu, N. M. Wereley,2008,Journal of Aircraft, 45(3): 945–953。
- **DOI**:10.2514/1.32736
- **核心发现**:把磁流变(MR)半主动阻尼用于直升机乘员座椅悬置,可在不同激励频率/量级下在线调节阻尼,兼顾低频隔振与高频衰减,是 MR 技术在直升机传递路径减振中的代表工作(同类早期工作:Choi & Wereley, J. Aircraft 42(5):1288–1295, 2005)。更近期的机身侧应用见 Wang et al., "Design and control of helicopter main reducer semi-active vibration isolation system based on MR damper", J. Intell. Mater. Syst. Struct., 2023, DOI: 10.1177/1045389X231157362(主减速器 MR 半主动隔振系统设计与控制)。Eurocopter 的被动+主动综合方案见 Konstanzer et al., "Recent advances in Eurocopter's passive and active vibration control", AHS 64th Forum, 2008(经 Scheidler & Asnani 2016 文献列表核实)。

**对该子问题的初步结论**:直升机在旋翼/主减速器-机身接口上形成了成熟的"隔振层":反共振类隔振器(DAVI→节点梁→LIVE/液弹性)可把 N/rev 主通过频率的传递率压低 90–99%以上并已批量装机;双线摆吸振器在旋转系内自调谐抵消桨毂剪力;主动撑杆、主动 LIVE 与 MR 半主动座椅/减压器覆盖了更宽频带与工况变化。这一整套"传递路径工程"是多旋翼几乎完全没有的。

---

## C3 多旋翼/四旋翼现有的减振措施及效果

### C3-1 Vibration analysis of a UAV multirotor frame
- **作者/年份/出处**:J. Verbeke, S. Debruyne(KU Leuven),2016,Proc. ISMA2016 including USD2016(鲁汶大学模态测试方向)。
- **链接**:https://past.isma-isaac.be/downloads/isma2016/papers/isma2016_0797.pdf
- **核心发现**:对一台六旋翼机架做完整实验+有限元模态分析。实测电机-螺旋桨单元是主要振源,且(塑料)螺旋桨不平衡是主导:径向激振力从 500 rpm 的 0.1 N 近乎按转速平方增长到 4000 rpm 的 5.9 N(8 in 塑桨);整机机架前 7 阶模态为 86/93/106/120/312/339/672 Hz,阻尼比仅 0.72%–1.58%。作者用模型找出中心板上"低振动区"指导电子设备安装位置——这是"模态规划/布局选位"式减振在多旋翼上的代表性工作。

### C3-2 Vibration-Isolating Platform for Multirotor Aerial Vehicles
- **作者/年份/出处**:A. C. Brown, B. Anderson, T. W. McLain(Brigham Young University),2022,AIAA SciTech 2022 Forum, Paper 2022-1647。
- **DOI**:10.2514/6.2022-1647
- **核心发现**:为多旋翼设计一块搭载 IMU/载荷的隔振平台,针对电机-螺旋桨激起的高频振动做被动隔振设计与分析,以 IMU 实测验证隔振效果;代表了目前多旋翼界最常见的做法——把传感器/云台用弹性垫(O 形圈、硅胶柱、EVA 垫)与机架解耦。工程实践侧的官方文档如 PX4 飞控手册 "Vibration Isolation"(https://docs.px4.io/main/en/assembly/vibration_isolation.html)给出了隔振垫选型与振动阈值建议(行业惯例:IMU 振动加速度宜低于约 0.5–2.5 m/s² 量级;Analog Devices 技术文章实测某四旋翼 50% 推力时 IMU 处出现约 2.8 g、300 Hz 的振动峰,https://www.analog.com/en/resources/technical-articles/vibration-effects-drone-imus.html)。

### C3-3 Vibration damping of aircraft propeller blades using shunted piezoelectric transducers
- **作者/年份/出处**:M. Morad 等,2021,IOP Conference Series: Materials Science and Engineering, 1172: 012007。
- **DOI**:10.1088/1757-899X/1172/1/012007
- **核心发现**:把分流(shunted)压电片贴在无人机复合材料螺旋桨上,利用电阻/电阻-电感电路耗散桨叶振动能量,实测降低桨叶振动响应;是目前少见的"在多旋翼振源(桨叶)上加阻尼"的实验工作,可视为直升机摆振阻尼器思路在小型螺旋桨上的对应物,但尚未见批量应用。被动压电分流的理论综述可参考 Yan et al., "Shunt Damping Vibration Control Technology: A Review", Applied Sciences, 7(5):494, 2017(https://www.mdpi.com/2076-3417/7/5/494)。

### C3-4 Parameter optimization to avoid propeller-induced structural resonance of quadrotor type unmanned aerial vehicle
- **作者/年份/出处**:A. Tullu, Y. Byun, J. N. Kim, B. S. Kang(釜山大学),2018,Composite Structures, 193: 63–72。
- **链接**:https://www.sciencedirect.com/science/article/pii/S0263822317336589
- **核心发现**:提出设计准则:让无人机整机结构最低阶固有频率高于螺旋桨最大工作激励频率(1×转速及桨叶通过频率),并通过机臂长度/直径等结构参数优化实现"避共振"。这是多旋翼上对应直升机"频率图/调频设计"的少数正式文献。注意:主动的在线变频避振(RPM 规划)在本次检索中未找到系统性的同行评审一手文献,仅有结构与电机隔振类工作——该方向目前更多停留在工程实践层面。

### C3-5 Multi-Objective Design Optimization of Multiple Tuned Mass Dampers for Attenuation of Dynamic Aeroelastic Response of Aerospace Structures
- **作者/年份/出处**:V. E. L. Gasparetto, J. Reid, W. P. Parsons, M. S. A. ElSayed 等,2023,Aerospace, 10(3): 235。
- **DOI**:10.3390/aerospace10030235
- **核心发现**:给出多自由度多重调谐质量阻尼器(MTMD)的遗传算法多目标优化框架(质量代价 vs 响应抑制),在桁架天线结构上实现指向误差最大降低 62%(PSD 阵风)/39.2%(离散阵风),最大响应降幅可达 87.6%(附加质量 23.9% 时)。虽案例为航天结构,但该框架可直接迁移到多旋翼机臂/中心板的一阶弯曲模态抑制;UAV 专用的 TMD 亦见于专利(US11548626B2 "Tuned mass damper for aircraft")与云台周期共振器实验("Attenuation of vibrations in a drone camera by periodic resonator metamaterials: experimental analysis", 2024, https://www.researchgate.net/publication/385033999)。

**对该子问题的初步结论**:多旋翼现有减振手段集中在"末端被动隔离"(电机硅胶垫、IMU/云台隔振板)与少量"结构避共振"设计(固有频率错开激励频率);振源端阻尼(压电分流桨叶)与机臂 TMD/超材料处于实验室阶段。总体上缺乏像直升机那样的成体系分层(源头-路径-末端)减振设计,效果数据也远不如直升机文献系统、定量。

---

## C4 直升机与多旋翼振动水平的对比(或各自典型量级)

### C4-1 Helicopter Vibration Control – A Survey(量级数据部分)
- 同 C1-1(Reichert, 1980)。
- **关键数据**:1955–1980 年间直升机机舱振动水平从 0.3–0.6 g 降至约 0.1 g;美国陆军 AAH/UTTAS 招标规范原要求 <0.05 g,因无厂商达标放宽至 0.1 g;NASA 1976 年建议的目标值为 0.02 g。Straub & Byrns 1986(C1-2)给出的 OH-6A 基线亦在此范围:平飞 4Ω 座椅振动约 0.1–0.5 g(随速度增长)。

### C4-2 A Generalized Index for the Assessment of Helicopter Pilot Vibration Exposure
- **作者/年份/出处**:A. Tamer, A. Zanoni, A. Cocco, P. Masarati(米兰理工),2021,Vibration, 4(1): 133–150。
- **DOI**:10.3390/vibration4010012
- **核心发现**:明确"直升机振动高于固定翼飞行器"是公认事实,主导频率为 ω = Nb·Ω(N/rev,通常 10–25 Hz,恰落在人体最敏感频段);对比并采用 ISO 2631-1(座椅面加权加速度)、NASA Ride Quality、美陆军 ADS-27A "Intrusion Index" 三类标准。直升机侧的权威标准文件:US Army AMCOM, ADS-27A-SP "Requirements for Rotorcraft Vibration Specifications, Modeling and Testing", 2006(https://www.avmc.army.mil/Portals/51/Documents/TechData%20PDF/ADS27ASP.pdf)。乘客不舒适性评估见 Özkurt 等 "From Helicopter Vibrations to Passenger Perceptions: A Closer Look on Standards", VFS Forum 76, 2020(https://www.researchgate.net/publication/345944017)。

### C4-3 Influence of multicopter-induced vibrations on the measurement accuracy of optical particle counters
- **作者/年份/出处**:K. zum Berge, A. Platis, J. Bange(图宾根大学),2026,Aerosol Science and Technology。
- **DOI**:10.1080/02786826.2026.2747765
- **核心发现**:在 DJI Matrice 300 多旋翼上系统研究机振对载荷传感器的干扰:旋翼启动后光学粒子计数器测得的颗粒浓度骤降,证明主因是推进系统高频振动而非下洗流;加装阻尼后飞行中总体加速度幅值约 ±5 m/s²(≈0.5 g)。给出了多旋翼机架/载荷处在飞行状态下的实测量级,并强调传感器减振集成的重要性。

### C4-4 An investigation on the structural vibrations of multi-rotor passenger aircraft(doi 10.1177/17568293231199097)
- **作者/年份/出处**:Chen 等,2023,International Journal of Micro Air Vehicles(SAGE)。
- **链接**:https://journals.sagepub.com/doi/full/10.1177/17568293231199097
- **核心发现**:对大型多旋翼载人飞行器(eVTOL 级)的结构振动实测表明,机臂振动以 200 Hz 以下低频成分为主,电机转速及其谐波为主导激励;结合 Verbeke & Debruyne 2016(C3-1,机架模态 86–672 Hz、激振力 0.1–5.9 N)可见:小型多旋翼的螺旋桨通过频率(几十至 200 Hz)常与机架低阶模态直接重叠,而直升机 N/rev 是少数固定单频。
- **补充(非同行评审)**:Verbeke 2016 原文只比较了"直升机类 > 固定翼",并未直接比较多旋翼与直升机的振动高低;**直接对比两类飞行器振动水平的同行评审一手文献,本次检索未找到**——现有做法是分别引用两侧数据(直升机座椅 0.1 g 量级 vs 多旋翼机架/传感器 0.1–0.5 g 宽带量级)。

**对该子问题的初步结论**:直升机经数十年治理,驾驶舱/机舱振动约为 0.1 g(规范上限)量级、集中于单一 N/rev 单频;多旋翼机架与传感器处实测可达 0.1–0.5 g 的宽带振动(几十至数百 Hz),频率落在传感器与结构件的敏感/谐振区。注意:文献并不支持"多旋翼振动一定比直升机大"的笼统说法——两者的差别更多在于**频谱结构与治理手段**:直升机是"高幅值单频、被充分治理",多旋翼是"中等幅值宽带、基本未治理"。严格意义上的同口径对比研究缺失,本身即是研究空白。

---

## C5 研究空白:多旋翼相比直升机缺少哪些系统性减振环节

综合上述文献,可以明确指出多旋翼缺失的四个系统性环节(每条对应的文献依据):

1. **源头载荷释放与耗散层缺失**(对应 C1):直升机有挥舞/摆振铰、摆振阻尼器、桨叶/桨毂摆式吸振器、HHC/IBC;多旋翼的刚性桨+刚性电机直连机臂,唯一"阻尼"来自结构材料自身(Verbeke 2016 实测机架模态阻尼比仅 0.7%–1.6%)。
2. **传递路径隔振层缺失**(对应 C2):直升机主减速器与机身之间有 DAVI/LIVE/液弹性/双线摆等批量装机隔振环节;多旋翼电机直接用螺丝硬连在机臂上,仅传感器端有橡胶垫级隔振(Brown et al. 2022)。
3. **频率规划与规范体系缺失**(对应 C4):直升机设计流程含频率图、模态分离、ADS-27A/ISO 2631 振动规范(Reichert 1980;ADS-27A-SP 2006);多旋翼只有零星的"固有频率避开激励"研究(Tullu et al. 2018),Verbeke 2016 明确指出"对典型无人机机架做完整结构振动分析的公开工作非常少"。
4. **多源激励的相位不确定性**:多旋翼各电机独立调速,六个旋翼的激振相对相位任意,形成宽带、非平稳激励(Verbeke 2016),这使直升机式"锁定 N/rev 单频吸振/隔振"方案不能直接照搬,而针对性的宽带方案文献仍然稀少。

**文献中明确指出的开放问题**:
- Scheidler & Asnani 2016(NASA):电动化旋翼机中"分布电风扇产生的振动特性尚不清楚"(原文:the nature of the vibration generated by electric fans distributed throughout an aircraft is not understood),且变速传动将使固定单频假设失效——这正对应多旋翼的变速电机场景。
- zum Berge et al. 2026:多旋翼机振对精密载荷的干扰机理与传感器隔振集成是现实而未充分解决的问题。
- 未找到一手文献支撑的方向(检索过但缺乏同行评审结果):面向多旋翼的在线转速规划/变频避振(resonance avoidance by RPM scheduling)、电机-机臂接口的液弹性/反共振式隔振器、桨毂级离心摆吸振器的微小型化。

---

## 研究空白与可深入的方向(总结)

1. **把直升机"分层减振"方法论移植到多旋翼**:即"源头阻尼(压电分流桨叶/阻尼涂层)→ 电机-机臂接口隔振(小型反共振/LIVE 式隔振垫)→ 中心板 TMD/MTMD → 传感器末端隔离"的全链路设计;现有文献每层都有零星工作(见 C3),但没有一篇做过系统集成的整机验证。
2. **宽带/变频激励下的吸振与隔振**:针对多电机独立调速导致的非定常、多频激励,研究自适应/半主动方案(如 MR 隔振垫、可调 TMD、双线摆的自调谐特性在变转速下的鲁棒性),弥补直升机单频方案不能直接迁移的空白。
3. **同口径的"直升机 vs 多旋翼"振动对比实验**:统一度量(如 ISO 2631 加权加速度或结构响应谱),补上 C4 指出的缺失的直接对比文献,同时厘清"多旋翼振动严重"的具体频段与量级。
4. **转速规划/变频避振的正规化研究**:把"哪些转速-模态组合应回避"纳入飞控分配器设计(目前只有结构侧的 Tullu 2018 静态准则,未见动态 RPM 规划的一手文献)。
5. **轻量化代价分析**:Reichert 1980 强调振动规范须现实,否则带来重量惩罚;多旋翼对重量/续航更敏感,吸振器/隔振器的质量-效果 Pareto 设计(可借 Gasparetto 2023 的 MTMD 多目标框架)是必要的工程基础。
6. **传感器级影响的量化**:沿 zum Berge 2026 的思路,系统量化机振对 IMU、磁力计、光学载荷误差的作用机理,为"减多少才够"提供指标依据。

---

### 收录文献一览(共 18 条主条目 + 若干补充链接)

| 编号 | 子问题 | 文献 |
| --- | --- | --- |
| C1-1 | C1 | Reichert, ERF 1980, Helicopter Vibration Control – A Survey |
| C1-2 | C1 | Straub & Byrns, NASA CR-4031, 1986 |
| C1-3 | C1 | Quaranta et al., JGCD, 2013, 10.2514/1.57188 |
| C1-4 | C1 | Marr et al., ERF(液弹性摆振阻尼器) |
| C2-1 | C2 | Scheidler & Asnani, Inter-Noise/NASA, 2016 |
| C2-2 | C2 | Flannelly, US Patent 3,322,379, 1967(DAVI)+ Bartlett NASA 1974 + Bell US3945628A(节点梁) |
| C2-3 | C2 | Halwes, AHS Forum, 1980(LIVE)+ US6431530B1 + 西工大学报 2026 综述 |
| C2-4 | C2 | Paul, US Patent 4,218,187, 1980(双线摆)+ Shi et al. MMT 2013 |
| C2-5 | C2 | Hiemenz/Hu/Wereley, J. Aircraft, 2008 + Wang et al. JIMSS 2023 + Konstanzer et al. 2008 |
| C3-1 | C3 | Verbeke & Debruyne, ISMA 2016 |
| C3-2 | C3 | Brown/Anderson/McLain, AIAA SciTech 2022 + PX4 文档 + ADI 技术文章 |
| C3-3 | C3 | Morad et al., IOP MSE, 2021 + Yan et al. Appl. Sci. 2017 |
| C3-4 | C3 | Tullu et al., Composite Structures, 2018 |
| C3-5 | C3 | Gasparetto et al., Aerospace, 2023 + US11548626B2 + 超材料云台实验 2024 |
| C4-1 | C4 | Reichert 1980(量级数据)+ Straub 1986 基线 |
| C4-2 | C4 | Tamer et al., Vibration, 2021 + ADS-27A-SP + Özkurt et al. VFS 2020 |
| C4-3 | C4 | zum Berge/Platis/Bange, Aerosol Sci. Technol., 2026 |
| C4-4 | C4 | Chen et al., Int. J. Micro Air Vehicles, 2023 |

# E. 多旋翼本体的设计与工作方式 —— 驱动、转速、桨叶、电气与振动输入清单

> 文献调研范围:多旋翼/四旋翼**本体侧**的驱动形式、转速控制方式、桨叶设计、ESC 电气特性,以及由此汇总的**振动输入完整清单**(E5 为核心交付)。
> 检索时间:2026-12-15;检索工具:WebSearch + 网页阅读器(T-Motor 商店页/MDPI 全文/PMC 全文核对)。
> 与本地资料的关系:激励机理细节见《A_激励源.md》(本文件大量交叉引用其定量数据);结构响应见《B_结构动力学.md》;直升机侧对照构型见《D_直升机旋翼传动与变距.md》(D2-2 的直升机 NR-频率换算表与本文件 E2 表为同一格式,可直接对照)。
> 凡标注【未核实】者为检索未获得一手出处的估计值或社区/工程经验,引用前需自行验证。

---

## E1 驱动形式:外转子 BLDC 直驱(无减速器)是绝对主流,大型机出现减速器例外

### E1-1 直驱结构:桨直接锁在外转子上
- **典型结构**:多旋翼动力单元 = 外转子(outrunner)无刷直流电机 + 电调(ESC)+ 定距桨。定子(铁芯+绕组)固定在电机座上,永磁体贴在**旋转的外壳(钟形转子/bell)**内壁,桨夹直接锁在外转子上——**电机轴即桨轴,无任何减速器**。Huang et al. 2025(Drones 9(9):643)对这一结构有明确描述:"Due to the direct connection between the blades and the motor shaft, the blades are tightly attached to the motor casing",并说明电机外径受桨根不产生升力的死区限制。
- **槽数/极数(决定电磁阶次,衔接 E4/E5)**:小型多旋翼电机经典配置 **12N14P(12 槽 14 磁钢)= 7 对极**;试验文献 Moreira et al. 2024(Aerospace 11:274)的电机为 28 极 = 14 对极;大型重载电机用更多极:Huang et al. 2025 的 29 寸桨电机为 **36 槽 30 极 = 15 对极**,并明确"同槽数下极数越多转矩越大"。
- **来源**:Huang, Wu, Xu & Li, "Selection and Optimization of Motor KV Values for Multi-Blade and High-Load Ratio UAVs", Drones 9(9):643, MDPI, 2025,DOI: 10.3390/drones9090643(全文已核对,https://www.mdpi.com/2504-446x/9/9/643)。

### E1-2 KV 值-桨匹配(直驱的实现方式:用"多极低速大转矩电机"替代减速器)
- **KV 的定义与匹配律**:KV × 电池电压 ≈ 空载转速(rpm);载荷下转速略低。**桨越大 → 转速越低 → KV 越低、极数越多、电机直径越大**。厂商经验数据(T-Motor 官方博客 "Drone Motor and Propeller Matching Guide",https://shop.tmotor.com/blog/drone-motor-propeller-matching-guide):
  - 5 寸穿越机:4S 电池 KV 2300–2800,6S KV 1600–2100(Oscar Liang, https://oscarliang.com/motels ;FliteTest 论坛社区表:5×5 桨 2000–2200 KV);
  - 9–10 寸航拍(F450 级):**KV 920–980**(T-Motor 官方推荐区间);
  - 12 寸级 6S:目标转速约 4500–5500 rpm → KV 400–500;
  - 15–17 寸 X 级重载:低 KV、6S/8S(Oscar Liang 桨-电机-电池对照表,https://oscarliang.com/table-prop-motor-lipo-weight);
  - 农业植保机(10–30 L 药箱):**30–40 寸桨 + KV 100–170**(Bharat Sky Tech 农业机 KV 指南,https://bharatskytech.com/drone-motor-kv-rating-explained-... ;CUIPPWRJ EA118:KV 115 配 36–40 寸桨);
  - 29 寸 4 叶重载:学术最优算例 KV ≈ 116(见 E1-1 的 Huang 2025);载人级 T-Motor U15XL 低至 KV 38。
- **学术对照**:Huang 2025 把"KV-桨匹配"写成显式优化问题:固定电机体积(最大功率受限),枚举绕组匝数(KV 从 143.7 到 114.9 共 6 案),以恒功率转矩-转速特性与桨负载曲线匹配,得最优 KV=116.6、3212 rpm、转矩 5.06 N·m、拉力 12.83 kg(仿真),75% 油门实测 11.57 kg。该文还指出:**高 KV 电机恒转矩区宽,低 KV 电机恒功率区宽**,多叶大桨配低 KV 更合适。
- **直驱 vs 减速器的设计逻辑**:多旋翼用"外转子多极低速大转矩电机"直接满足大桨的低转速需求,换来无齿轮啮合频率(GMF,对照 D5-4 直升机齿轮振动)、结构简单、功率密度高;代价是**电磁转矩纹波直接作用于桨-机臂系统,无中间衰减环节**(对照 A4 初步结论)。

### E1-3 例外:大型多旋翼/eVTOL 的带减速器方案
- **行星减速器路线(低速飞行器/eVTOL)**:高转速电机 + 行星齿轮减速器放大转矩、降低桨转速,是低空飞行器电驱动的技术路线之一(ZW Gearbox,"What Technical Routes Are There for Motors and Gearboxes of Low-Altitude Aircraft",https://www.zwgearbox.com/blog/what-technical-routes-are-there-for-motors-and-gearboxes-of-low-altitude-aircraft ,厂商技术博客【非同行评审】)。eVTOL 电机研究的主流仍是直驱/高速直驱(如 Hwang et al. 2022, IEEE Trans. Transp. Electrif. 8:4255–4264 为 eVTOL 双定子 PMSM 直驱设计)。
- **皮带/减速传动**:活塞/涡油发动机多旋翼(油动机)必须用皮带或齿轮把发动机转速降到桨转速,属于工业惯例;**公开学术文献中未检索到"油动多旋翼皮带减速比与振动谱"的一手数据【未核实】**。
- **一体化环形电机(替代思路)**:Liben & Ludois 2021(IEEE Trans. Ind. Appl. 57:2342–2353)把桨与环形电机做成一体(自风冷,比转矩 6.25 N·m/kg),说明"用电机本体实现低速大转矩"是比减速器更受欢迎的路线。

### 初步结论(E1)
- 多旋翼本体的驱动形式 = **外转子 BLDC 直驱 + 定距桨**,无减速器、无离合器、无传动轴——这与直升机"发动机+主减速器+尾传动"的链路(D1/D5)形成第一个本质差异:**多旋翼没有 GMF 等传动系统激励源,但所有电磁激励直连桨与机臂**。
- KV-桨匹配有明确的工程数据链:5 寸/2000+ KV → 9-10 寸/~950 KV → 30-40 寸/KV 100-170;学术优化(Huang 2025)已把该经验变成显式设计方法,且其实验中观察到 **29 寸桨超过 3600 rpm 后"桨叶剧烈振动导致实测升力低于仿真"**——驱动-桨匹配本身就含振动边界。
- 减速器仅是例外(部分 eVTOL 行星减速、油动机皮带),公开一手数据缺乏,是本文件明确的研究空白。

---

## E2 转速变化:定桨距变转速控制与悬停转速数据表

### E2-1 控制逻辑(力矩 → 转速 → 推力)
- 四旋翼**桨距固定,推力只能靠改转速**:飞控输出期望力矩/力 → 分配器(mixer)给四个电机各自的目标转速 → ESC 调节电压/电流 → 电机转速变化 → 推力 T ∝ n² 与反扭矩 Q ∝ n² 变化。**俯仰/滚转 = 对侧电机差动转速,偏航 = 正反桨反扭矩差,总升力 = 四桨同增同减**。
- 每个电机的转速是**独立、连续、随姿态环(典型几 Hz 带宽)实时调节**的量——这是四旋翼谱里"多源近同频 + 拍频"(A3)的控制学根源。
- 例外即 E3 的变桨距路线(MIT ACL 等),用恒转速 + 变桨恢复直升机的控制解耦。

### E2-2 典型悬停转速数据表(核心数据,按桨尺寸)
换算式:**1P(Hz) = rpm/60;BPF(Hz) = 叶数 × rpm/60**。

| 桨尺寸级别 | 代表机型/动力 | 悬停转速 rpm | 1P 转频 Hz | BPF Hz(叶数) | 数据出处/核实状态 |
|---|---|---|---|---|---|
| **5 寸竞速/穿越**(AUW 0.6–0.8 kg,4S/6S,KV 1600–2800) | 2207 电机 + 5×4.5 三叶 | ≈ **5000–8000** | 83–133 | **250–400**(3 叶) | 【估算,未核实】由台架 T∝n²D⁴ 关系与社区悬停推力(~170 g/桨)外推;同型桨同转速下 7 寸桨推力约为 5 寸 3.8 倍(UAVModel 博客,https://blog.uavmodel.com/5-inch-vs-7-inch-fpv-build-... ) |
| **9–10 寸航拍** | DJI Phantom 2,DJI 9443(9.4×4.3 两叶),5400 rpm 悬停 | **≈ 5400** | **90** | **180**(2 叶) | Lee & Lee 2020, Phys. Fluids 32:047107(见 A2-4,**已核实**) |
| 10 寸塑料桨测试点 | 10 寸两叶,5160 rpm 工况 | **5160** | **86** | **172** | Verbeke & Debruyne 2016, ISMA2016(A1-1/B1-1,**已核实**);F450+9443/1045 悬停 rpm 与此同量级【未核实具体值】 |
| **15 寸级**(X 级重载/大型摄影六轴;早期轻农业) | KV380 级电机(MN3508 类)+ 15×5 两叶 | ≈ **3000–4500** | 50–75 | **100–150**(2 叶) | 【估算,未核实】由 T∝n²D⁴ 与 KV380 级动力惯例推算;T-Motor MN3508 KV380 台架数据图存在(ResearchGate fig. 335258762)但本次未能打开取值 |
| **29–30 寸以上重载** | 29 寸 4 叶(MAD FLUXER PRO 29×8.7)+ KV116 电机 | 额定区间 **1400–3600**;最优匹配点 **3212 rpm/12.83 kg**;75% 油门 11.57 kg | 23–60(区间),**≈53.5** @3212 | **160–213**(4 叶),214 @3212 | Huang et al. 2025, Drones 9:643(**已核实**) |
| 30–40 寸农业主流 | 植保机 KV100–170 配 30–40 寸桨 | 与上行同量级【具体悬停 rpm 未核实】 | ~25–55 | — | Bharat Sky Tech / CUIPPWRJ 产品规格;DJI Agras T30(30 寸桨)悬停 rpm【未核实】 |
| 48 寸超大桨参考 | 48 寸桨 20 kgf @ 1880 rpm(台架例) | 1880 | **31.3** | — | Tyto Robotics 技术文章(https://www.tytorobotics.com/blogs/articles/how-to-calculate-propeller-thrust ) |

> 该表与 D2-2(直升机典型 NR 表:1P ≈ 4–6.4 Hz,N/rev = 叶数×1P)直接对照可得出关键结论:**多旋翼的 1P 频率(50–130 Hz)比直升机(≈4–6 Hz)高一个数量级以上,恰好落进机臂与整机低阶结构模态频带(B1:86–672 Hz)——这是四旋翼振动严重的频率学根源之一。**

### E2-3 悬停差动转速的典型量级
- 姿态保持需要的推力增量通常仅百分之几,由 T ∝ n² 反推,单电机转速偏离名义值约 0.5–2%:以 5400 rpm 计即 **30–110 rpm("几十 rpm"量级)**【由控制需求推算的工程估计,未找到四旋翼悬停 ΔN 统计分布的一手文献,未核实】。
- 间接实验锚点:Turhan, Rezgui & Azarpeyvand 2026(Drones 10:302,A3-1)在双桨系统上**主动设定 ΔN = 0–300 rpm**,其中 ΔN=50 rpm 属典型小差动,对应 5 叶桨 BPF 拍频 4.17 Hz——证明几十 rpm 的差动既是常态、也是可控制的实验变量。

### 初步结论(E2)
- 定桨距变转速 = **激励频率是"扫频变量"而非"常数"**:与直升机恒定 NR(D2)相比,多旋翼每个电机的 1P/BPF/电磁阶次都随油门与差动漂移,使"避开共振"在源端不可能,只能靠结构侧避频(B1-2/B5)——Bapat 2024 的"变转速飞行器无法避开所有转速,必须同时调刚度与阻尼"即此结论的文献表述。
- 悬停转速表已建立:5 寸(≈5000–8000 rpm,估算)、9–10 寸(5160–5400 rpm,实测锚点)、15 寸(≈3000–4500 rpm,估算)、29 寸以上(1400–3600 rpm,实测锚点);对应 1P 50–133 Hz、BPF 100–400 Hz。
- 差动转速几十 rpm → 1P 拍频零点几到 2 Hz、BPF 拍频几 Hz,落在姿态环带宽附近(与 A3 结论闭环)。

---

## E3 桨叶设计:两叶定距注塑桨为主流,折叠桨用于大型机,变桨距是研究性例外

### E3-1 两叶定距桨的结构与制造偏差
- **气动/几何特征**:小型多旋翼桨为低雷诺数翼型(Re_c ≈ 4×10⁴–3×10⁵,Lee & Lee 2020),小尺寸下翼型相对厚度小、近似平板翼型特征,带出厂固定扭转角/桨距(如 9443 = 9.4 寸直径 × 4.3 寸桨距);材料为注塑塑料(低端)或碳纤(高端)。D 文件 D3-2/D3-3 的直升机翼型族谱与负扭转设计在商品多旋翼桨上基本不存在系统剪裁。
- **注塑公差 → 质量不平衡(1P 的直接来源)**:
  - 商品桨出厂不逐桨动平衡,平衡品质参照 ISO 21940(刚体转子平衡标准)评估——Tyto Robotics 白皮书 "Propeller Balancing to Enhance UAV Performance"(https://www.tytorobotics.com/blogs/articles/propeller-balancing-to-enhance-uav-performance-white-paper ,含 ISO 21940 对照与动平衡工艺)。
  - 定量影响:13 寸不平衡桨 @5000 rpm 振动速度 +12%(Tyto 实验转述,Defense Advancement 报道);A 域锚点:8 寸商品塑料桨径向振动力 0.1 N(500 rpm)→ 5.9 N(4000 rpm),∝Ω²(Verbeke 2016,A1-1);0.005 g 缺陷即可产生清晰 1P 峰(Ghalamchi 2018,A1-2)。
  - Zou et al. 2025, "Dynamics Model of a Multi-Rotor UAV Propeller and Its Fault Detection", Drones 9(3):176(https://www.mdpi.com/2504-446x/9/3/176 )给出不平衡转子动力学建模(不平衡质量相对桨质量为小量)。
  - 制造路线差异:3D 打印(FFF)桨与注塑桨的性能对比见 Popișter et al. 2025(PMC12158054)——打印桨公差更大,通常需手工平衡。
- **碳纤 vs 塑料**:碳纤桨刚度大(E 量级见 B2-5 的碳管数据)、模态高,但阻尼更低;塑料桨便宜但公差与磨损(桨缘腐蚀改变平衡)都会随时间恶化 1P——T-Motor 官方维护指南要求定期检查裂纹/磨损/振动(uav-en.tmotor.com/blog/uav-propeller-inspection-replacement-guide.html)。

### E3-2 折叠桨
- **用途**:大桨(20 寸以上)为便携与抗摔普遍采用桨根铰链折叠(DJI M600 级、Xoar 折叠碳纤桨产品线,https://www.xoarintl.com/multicopter-propellers/... )。
- **动力学代价**:折叠桨在桨根引入**铰链销、耳片与根部间隙**——离心力把桨叶甩直锁死,但铰链间隙/微动使桨叶存在附加自由度:Aerodine Composites 对比文章指出折叠桨根部造成气动不连续与应力集中(https://www.aerodinecomposites.com/news/folding-vs-rigid-uav-propellers-tactical-composite-stresses );含铰链刚体模态与机体模态耦合的建模可参考 Berkeley HiPeRLab 的铰链四旋翼工作(arXiv:2103.16632)。
- **【未核实】**折叠桨铰链间隙对 1P/铰链模态振动幅值的定量贡献,未找到一手实测文献(明确空白)。

### E3-3 变桨距多旋翼:研究性例外
- **MIT ACL 变桨四旋翼(经典)**:Michini, Redding, Ure, Cutler & How, "Design and Flight Testing of an Autonomous Variable-pitch Quadrotor", ICRA 2011;项目页 https://acl.mit.edu/projects/variable-pitch-quadrotor —— **电机维持恒转速,桨距 0.07 s 内可从正桨距摆到负桨距**,用总距式变桨恢复"推力与转速解耦"的直升机式控制。后续:"Analysis and Control of a Variable-Pitch Quadrotor for Agile Flight", ASME J. Dyn. Syst. Meas. Control 137(10):101002, 2015(机动性/敏捷性收益分析)。
- **能耗优化**:Sheng & Abrego 2016, "Control and Optimization of a Variable-Pitch Quadrotor with Minimum Energy", Energies 9(4):232(https://www.mdpi.com/1996-1073/9/4/232 )——变桨在载荷/任务变化时可提高悬停效率(引出"变桨增大最大起飞重量"的结论,亦见 Podsędkowski et al. 2020, Energies 13:5264,变距桨实验测试,DOI: 10.3390/en13205264)。
- **系统综述**:arXiv:2309.16075, "A review of variable-pitch propellers and their control strategies"(2023)覆盖变桨距收益与控制策略谱系。
- **周期变距(cyclic)与无自动倾斜器方案**:Paulos & Yim 2018, "Cyclic Blade Pitch Control Without a Swashplate for Small Helicopters", J. Guid. Control Dyn.(https://www.modlabupenn.org/wp-content/uploads/2018/05/paulos_cyclic_blade_pitch_JGCD_2018.pdf )演示了小旋翼上不靠自动倾斜器实现周期变距的可行路径;直接把 cyclic 变距用于四旋翼整机的研究稀少【Gremillion/马里兰大学的旋翼周期变距四旋翼工作检索未见原文,未核实】。
- **eVTOL 变桨产品**:大型 eVTOL 的巡航螺旋桨采用变距(顺桨/变速)是行业常见做法,但**具体型号谱系与振动数据本次未核实**;多旋翼构型的 eVTOL 升力桨主流仍是定距变转速。

### 初步结论(E3)
- 主流桨 = **两叶定距、注塑/碳纤、无铰链、无出厂动平衡**——三个"无"决定了 1P 不平衡激励天然存在且逐桨随机(与 D3-5 直升机逐桨配平+外场动平衡形成直接对照);注塑公差量级虽无统一标准数字,但 8 寸桨 0.1→5.9 N 的实测力幅与 13 寸桨 +12% 振动速度已给出后果量级。
- 折叠桨引入铰链自由度,是大型机潜在的附加振源,但定量文献缺失(空白)。
- 变桨距多旋翼(恒转速+变桨)在学术上成熟(MIT ACL 一脉),说明"定桨距变转速"是**成本与简单性选择而非必然**;一旦改为恒转速,1P/BPF 变成定频线,源端避频重新可行——这是"多旋翼为什么振动严重"叙事里的重要反事实论据。

---

## E4 ESC/电气:六步换相主流、FOC 兴起、PWM 载频 30–60 kHz

### E4-1 六步梯形换相 vs FOC
- **现状**:中小型多旋翼 ESC 长期以**无传感器六步梯形换相(six-step/trapezoidal BLDC)**为主——每次只导通两相,靠反电动势过零检测换相,控制简单、高速性能好、成本低(TI 应用笔记 slyt692 "Motor-control considerations for electronic speed control in drones",https://www.ti.com/lit/pdf/slyt692 ;DigiKey 论坛与 PMD 技术对比)。**六步换相固有的转矩纹波(每步转矩跳变)是电磁激励的主要来源之一**(PMDcorp: "Trapezoidal Commutation vs Sinusoidal vs FOC";Aomway: FOC 三相同驱、运行更平滑安静)。
- **FOC(磁场定向控制)**:正弦驱动、转矩纹波显著更低,近年在无人机 ESC 中兴起:大型重载已产品化——Huang 2025 的 29 寸桨系统采用 MAD AMPX ESC(峰值 200 A,**控制方式 FOC**);T-Motor P60-X 农业一体化动力(电机+ESC 集成,https://shop.tmotor.com/products/p60-x-agricultural-integrated-propulsion )、Hobbywing X-Rotor X15 亦为集成 FOC 方案。**两类方案的市场占比数字未核实**;定性判断:5-10 寸消费级仍以六步/BLHeli 类为主,30 寸级农业与重载正向 FOC 迁移。
- 与振动的关联(承接 A4):六步的换相转矩纹波频率 = 6 × 电角频率 = **6 × 极对数 × 转频**(7 对极即 42× 转频);FOC 消除该 6 阶族但保留齿槽/磁阻阶次。

### E4-2 PWM 频率与极对数
- **PWM 载频**:TI 明确给出无人机 ESC 期望 PWM 频率 **30–60 kHz**(因高速电机绕组电感低,需高载频做电流控制,且高于可听域); hobby ESC 常见 8–48 kHz 档位,低载频(8–16 kHz)产生可听"电流声"(slyt692 + 社区共识)。PWM 载频本身高于结构关切频带(对照 A4:通常不进入机臂模态)。
- **典型极对数**:12N14P → **7 对极**(小型);36N30P → 15 对极(29 寸级,Huang 2025);28 极 → 14 对极(试验电机,Moreira 2024)。电磁激励频率公式(电角频率):**f_e = p × rpm/60**;齿槽转矩阶次 = 槽数与极数的组合周期(12N14P 主阶次 84× 转频,依槽极配合而定;工程上常见可测的磁阻阶次为极对数/极数倍,即 7×/14×,见 A4-3 的实测 14 阶例证)。

### 初步结论(E4)
- 电气侧振动输入 = **齿槽/磁阻阶次(随转速移动的固定阶次线)+ 换相纹波(六步 6p× 转频;FOC 基本消除)+ PWM 载频(30–60 kHz,结构频带外)**;幅值上电机单独激励远小于带桨状态(Verbeke 2016),故电气激励是高频段的"次要但普遍"成分——与 A4 结论一致,本节补齐了"六步 vs FOC 占比、PWM 推荐 30–60 kHz(TI)、重载已用 FOC"的证据链。
- 可直接引用的对比实验空白:同一电机-桨系统换"六步 ESC vs FOC ESC"的机臂振动对比【未找到一手文献,未核实】——A 文件研究空白 5 的具体化。

---

## E5 振动输入完整清单(核心交付)

**说明**:频率公式中 Ω 为转速(rpm),f 为频率(Hz);典型范围取 E2 悬停转速表的上下限;幅值量级与作用方向引 A 文件实测与上文 E1–E4。这是"多旋翼本体侧振动输入"的总表,直升机侧对照见 D6。

| # | 激励类型 | 频率公式 | 典型频率范围(按桨尺寸,Hz) | 幅值量级 | 作用方向 | 关键出处 |
|---|---|---|---|---|---|---|
| 1 | **1P 桨叶质量不平衡**(含磨损/损伤后恶化) | f₁ = Ω/60 | 5 寸:83–133;9–10 寸:86–90;15 寸:50–75;29 寸+:23–60 | 交变力 ∝ m·e·Ω²:8 寸塑料桨 0.1 N(500 rpm)→ **5.9 N(4000 rpm)**;0.005 g 缺陷可测;13 寸不平衡桨 +12% 振动速度 | 旋转平面内径向离心力旋转矢量 + 经桨毂的交变力/力矩 | Verbeke 2016(A1-1);Ghalamchi 2018(A1-2);Tyto/Defense Advancement(E3-1) |
| 2 | **N/rev 旋翼间气动干扰 + 旋翼-机臂干扰**(悬停即存在) | f = B·Ω/60 及 2–6 次谐波(B=叶数) | 9–10 寸 2 叶:172–180 基频 + 谐波至数百 Hz;5 寸 3 叶:250–400;29 寸 4 叶:160–213 | 桨尖间距 <0.2D 时悬停平均推力损失 3–8%,**推力波动达孤立旋翼 2–4 倍**,噪声 +3–7 dBA;≥0.75D 时干扰消失 | 主要沿推力轴(Z 向,B3-1 实测 Z 向最强)+ 面内分量 | Alvarez & Ning 2020(A2-2);Lee & Lee 2020(A2-4);Zhou 2017(A2-1);Zawodny 2017(A2 补充) |
| 3 | **电磁齿槽/磁阻阶次** | f = p·Ω/60(p=极对数;齿槽阶次依槽极配合,12N14P 主阶次 84×转频) | 9–10 寸(7 对极,5400 rpm):630 Hz(以极数计 14× = 1260 Hz);29 寸(15 对极,2400 rpm):600 Hz | 无桨时电机力水平低;未补偿齿槽可被位置域补偿消除 69%(即未补偿时占电机自激励主份额) | 切向转矩纹波 → 机臂扭转;径向磁拉力 | Piccoli & Yim 2014(A4-1);Moreira 2024 的 14 阶实测(A4-3);E4 |
| 4 | **六步换相转矩纹波** | f = 6·p·Ω/60(7 对极 = 42× 转频) | 9–10 寸:≈3780 Hz @5400 rpm;5 寸 @6500 rpm:4550 Hz | 【结构中实测幅值未找到一手文献,未核实】机理上每步转矩跳变 | 切向转矩纹波 → 机臂扭转 | TI slyt692;A4-3(理论式);空白=A 文件研究空白 5 |
| 5 | **多源拍频/组合频率**(四电机转速近同不同) | Δf = k·(f_A−f_B),k=1 为 1P 拍、k=B 为 BPF 拍;另有和频 | 1P 拍:0.5–2 Hz(ΔN 几十 rpm);BPF 拍:数 Hz(5 叶桨 ΔN=50 rpm → 4.17 Hz,ΔN=300 → 25 Hz) | 幅值为两源响应的干涉包络;**结构振动域的定量幅值未找到一手文献(未核实)**,声学域有 dB 数据 | 同被调制源(1P 径向、BPF 轴向) | Turhan 2026(A3-1);Tinney & Sirohi 2018(A3-2);Guan 2021(A3-3) |
| 6 | **前飞 1P 气动载荷**(入流不均/斜流) | f = Ω/60(1P 面内力+力矩;方位 90° 峰/270° 谷) | 同第 1 行频率,但悬停→前飞幅值单调增大(入流角 0°→90°) | 载荷 RMS 随入流角增大;2 叶桨大入流角下 **2×BPF 可与 BPF 相当甚至更高**;1P 面内矩随入流角 9°→20° 持续增大 | 面内力 + 俯仰/偏航力矩(经电机座传机臂) | Moreira 2024(A5-1);Yan 2024(A5-2);Leng 2019(A5-4) |
| 7 | **桨叶气动弹性**(柔性桨变形-载荷耦合,大桨明显) | 桨叶挥舞/扭转固有模态与 1P/BPF 相遇即放大;无固定公式 | 29 寸 4 叶实测:>3600 rpm 出现剧烈桨振动致升力损失(该转速 1P=60 Hz、BPF=240 Hz) | 实测后果:升力低于 CFD 预测(定量幅值论文未给出) | 多向(挥舞→轴向,扭转→切向) | Huang 2025(E1-1,实测);Sodja 2014(A5-3,机理) |
| 8 | (背景)PWM 载频与开关噪声 | f = PWM 频率 | 30–60 kHz(TI 推荐);8–48 kHz 档位 | 结构频带外,主要影响电气噪声/可听声 | — | TI slyt692(E4-2) |

> 与直升机输入清单(D6/D5-4)的对照结论:多旋翼**没有** GMF、传动轴阶次与发动机谐波,但增加了**拍频(直升机单转速源无此现象)与电磁直连阶次**;其 1P/BPF 频率高出直升机一个数量级且随油门扫频,全部直接作用于轻阻尼机臂(B 域)。

---

## E6 典型实测谱:频段分布、悬停 vs 前飞

### E6-1 al-Haddad et al. 2025(本地已有数据集,已打开全文核对)
- **出处**:Al-Haddad, Jaber, Hamzah, Kraiem, Al-Karkhi & Flah, "Multiaxial vibration data for blade fault diagnosis in multirotor unmanned aerial vehicles", Scientific Data 12:1383, 2025,DOI: 10.1038/s41597-025-05692-4(开放获取,PMC12331888;数据:Figshare 10.6084/m9.figshare.28765640)。
- **试验设置**:DJI Mini 2(249 g 四旋翼,桨约 7–7.5 寸级【论文未载明桨几何与电机 rpm,未核实】),ADXL335 三轴模拟加速度计(±3 g,带宽 1600 Hz)贴于**四臂中心线交汇的几何中心**,NI USB-6008 采集(约 1 kHz 有效采样:420 s 记录约 40 万样本),室内定高 1.2 m 悬停;工况:健康/切边损伤/贴片不平衡,每工况 5 次重复。
- **谱形态结论(原文 Technical Validation)**:健康状态呈**"较均匀的低频特征"(relatively uniform low-frequency signature)**;损伤/不平衡状态出现**明显的峰与谐波成分(noticeable peaks and harmonic content)**——即整机中心点谱由低频段主导,故障引入离散谱线(与 A1 的 1P 机理一致:Mini 2 级悬停转速对应 1P 约 100 Hz、BPF 约 200 Hz 量级【由同级机型推算,未核实】)。
- **用途**:健康 vs 故障三轴谱差即 1P 幅值对不平衡量的标定数据;采样率限制可用带宽至约 500 Hz,恰好覆盖 1P/BPF 主段。

### E6-2 其它实测谱锚点(均已在 A/B 文件收录,此处汇总谱形态)
- **Verbeke & Debruyne 2016(A1-1/B1-1)**:10 寸桨 5160 rpm 工况的单元力谱"集中于转频及其倍频";整机模态 86–672 Hz——**低阶转频谐波族与结构模态同带**是小型机谱的基本形态。
- **Lostaunau et al. 2024(B1-3)**:真实悬停飞行、机臂测点 Gabor 时频谱:**BPF 及其谐波显著**;装配松动时出现**非同步(非转频整数倍)成分**——"松动→异步谱线"是整机状态诊断指纹。
- **Intaratep et al. 2016(A2-5)**:四旋翼声谱中 **BPF、轴频(1/rev)及其谐波主导直至 6000 Hz**,4 桨比 2 桨宽带成分明显增加(声谱是结构载荷谱的代理)。
- **Perez et al. 2022, "Vibration energy harvesting on a drone quadcopter..."**, Mechanics & Industry 23(1)(https://www.mechanics-industry.org/articles/meca/full_html/2022/01/mi220019/mi220019.html ):四旋翼悬停振动能量的频域量化(能量收集视角),可作悬停谱形态的补充一手来源【本次仅核对到摘要级,谱细节未逐条核】。
- **量级参考(工程规范)**:ArduPilot 官方文档 "Measuring Vibration"(https://ardupilot.org/copter/docs/common-measuring-vibration.html ):IMU 合成加速度 **< 30 m/s² 可接受,> 60 m/s² 几乎必然出问题(含 clipping)**——给出了"整机实测谱总水平的合格线"。
- **悬停 vs 前飞**:【空白】未找到"同一四旋翼悬停与前飞结构振动谱对比"的一手文献;现有证据链为风洞载荷外推(Moreira 2024:轴向前飞角增大时主导成分从 1P 转为 BPF 及谐波、2×BPF 可反超)+ 机理(Yan 2024 的 1P 面内矩随入流角增大)。**这是明确的研究空白,用户项目可用同一架机补做。**

### 初步结论(E6)
- 四旋翼整机实测谱的公认形态:**1P(轴频)+ BPF 两大谐波族主导,叠加宽带干扰成分;低频段(几十至几百 Hz)集中了绝大部分能量**,恰好与机臂/整机低阶模态(十几 Hz–672 Hz,B 域)重叠;健康状态谱"均匀低频"、故障状态出现离散 1P 峰(al-Haddad 2025)。
- 电磁阶次线(630 Hz/1260 Hz 级,随转速移动)嵌在上述谐波族之间,是高频段的次要成分。
- 悬停 vs 前飞的结构谱直接对比数据缺失;现有风洞证据一致指向**前飞/斜流使 BPF 族幅值显著增大并出现 2×BPF 反超**——该空白与 A5/B 域结论互相印证。

---

## 研究空白与可深入方向(本域新增)
1. **四旋翼悬停差动转速 ΔN 的统计分布**:控制环记录(黑盒日志)即可提取,无一手文献,直接决定拍频谱形态(E2-3)。
2. **悬停 vs 前飞整机谱对比实验**:低成本可发表增量(E6-2 空白)。
3. **六步 vs FOC ESC 的机臂振动对比**:换 ESC 即可,区分度极高(E4-1 空白)。
4. **折叠桨铰链间隙的振动贡献定量**(E3-2 空白)。
5. **油动/带减速器多旋翼的传动激励谱**(E1-3 空白):皮带/行星减速在多旋翼上的 GMF 类比数据完全缺失。
6. 5 寸与 15 寸悬停 rpm 的精确文献锚点(表 E2-2 中两行为估算):可用 Tyto Robotics 公开台架数据库(database.tytorobotics.com)补齐。

---

## 附:图片素材线索汇总(优先频谱图,供后续提取插图)

| 文献 | 图 | 内容 | 适用小节 |
|---|---|---|---|
| **al-Haddad et al. 2025**(Sci Data 12:1383,PMC12331888) | **Fig. 7(首选)** | 五种工况(健康/损伤/不平衡)X 轴 FFT 谱对比,直接展示"健康均匀低频 vs 故障离散峰" | E6/E5-1 |
| 同上 | Fig. 8 | 健康 vs 损伤桨六层小波分解 | E6 |
| 同上 | Fig. 2 / Fig. 4 | 桨编号-故障施加方式 / 试验现场(DJI Mini 2+DAQ) | E6-1 |
| Verbeke & Debruyne 2016(ISMA2016_0797.pdf) | 转速-振动力曲线与 5160 rpm 谱线图 | 1P 谱线与 Ω² 力增长 | E5-1/E6-2 |
| Moreira et al. 2024(Aerospace 11:274) | 载荷谱瀑布图(入流角扫描,含 1P/BPF/14 阶标注) | 悬停 vs 斜流谱演化 + 电磁阶次 | E5-2/E5-3/E6 |
| Lostaunau et al. 2024(IEEE INSCIT) | Gabor 时频谱(悬停飞行 BPF 谐波跟踪) | 飞行实测谱 | E6-2 |
| Huang et al. 2025(Drones 9:643) | Fig. 15(升力-转速仿真 vs 实测分叉,>3600 rpm 桨振动致升力损失)、Fig. 13(KV 匹配图) | 大桨气弹振动边界 / KV-桨匹配 | E1-2/E5-7 |
| Piccoli & Yim 2014(RSS/扩展版 PDF) | 齿槽转矩位置域表征与补偿前后曲线 | 电磁阶次与 anticogging | E4/E5-3 |
| MIT ACL 变桨四旋翼项目页/视频 | 变桨四旋翼照片(恒转速+变桨执行机构) | E3-3 反事实论据 | E3-3 |
| Tyto Robotics 白皮书 | 桨平衡工艺与 ISO 21940 对照图、不平衡-噪声实验 | E3-1 | E3-1 |

---

## 附:本文件收录/引用文献清单(新引 14 条 + 交叉引用 A/B/D)

| # | 文献 | 出处/年份 | 小节 | 核对程度 |
|---|---|---|---|---|
| 1 | Selection and Optimization of Motor KV Values for Multi-Blade and High-Load Ratio UAVs(Huang, Wu, Xu, Li) | Drones 9(9):643, 2025, DOI 10.3390/drones9090643 | E1/E2/E5 | 全文核对(MDPI) |
| 2 | Multiaxial vibration data for blade fault diagnosis in multirotor UAVs(Al-Haddad et al.) | Scientific Data 12:1383, 2025, DOI 10.1038/s41597-025-05692-4 | E6 | 全文核对(PMC) |
| 3 | Motor-control considerations for electronic speed control in drones | TI App Note slyt692 | E4 | 条目级(TI 官网) |
| 4 | Trapezoidal Commutation vs Sinusoidal Commutation vs FOC | PMDcorp 技术文章 | E4 | 条目级 |
| 5 | Drone Motor and Propeller Matching Guide(KV-桨匹配) | T-Motor 官方博客 | E1 | 条目级 |
| 6 | How to Choose FPV Drone Motors / 桨-电机-电池对照表 | Oscar Liang | E1/E2 | 条目级 |
| 7 | What Technical Routes Are There for Motors and Gearboxes of Low-Altitude Aircraft | ZW Gearbox 博客 | E1 | 条目级(厂商,非同行评审) |
| 8 | Propeller Balancing to Enhance UAV Performance – White Paper(ISO 21940) | Tyto Robotics | E3 | 条目级 |
| 9 | Dynamics Model of a Multi-Rotor UAV Propeller and Its Fault Detection(Zou et al.) | Drones 9(3):176, 2025 | E3 | 条目级 |
| 10 | Design and Flight Testing of an Autonomous Variable-pitch Quadrotor(Michini, Redding, Ure, Cutler, How) | ICRA 2011(MIT ACL 项目页) | E3 | 项目页核对 |
| 11 | Analysis and Control of a Variable-Pitch Quadrotor for Agile Flight | ASME JDSMC 137(10):101002, 2015 | E3 | 条目级 |
| 12 | Control and Optimization of a Variable-Pitch Quadrotor with Minimum Energy(Sheng & Abrego) | Energies 9(4):232, 2016 | E3 | 条目级 |
| 13 | A review of variable-pitch propellers and their control strategies | arXiv:2309.16075, 2023 | E3 | 条目级 |
| 14 | Cyclic Blade Pitch Control Without a Swashplate for Small Helicopters(Paulos & Yim) | J. Guid. Control Dyn., 2018 | E3 | PDF 直链确认 |
| 15 | Design and Analysis of Dual Stator PSM for eVTOL Propulsion(Hwang et al.) | IEEE TTE 8:4255, 2022 | E1 | 引用确认(经 Huang 2025 参考文献) |
| 16 | Vibration energy harvesting on a drone quadcopter(Perez et al.) | Mechanics & Industry, 2022 | E6 | 摘要级 |
| 17 | Measuring Vibration(振动合格线 30/60 m/s²) | ArduPilot 官方文档 | E6 | 官方文档核对 |
| 18 | 倍亚/厂商规格:Bharat Sky Tech 农业机 KV 指南、CUIPPWRJ EA118、T-Motor U8-8Lite/P60-X/U15XL、Hobbywing X15、Aerodine 折叠桨对比、Xoar 折叠桨、UAVModel 5/7 寸对比 | 厂商页面 | E1/E2/E3 | 条目级(产品规格) |
| — | 交叉引用:Verbeke 2016;Ghalamchi 2018;Moreira 2024;Lee & Lee 2020;Alvarez & Ning 2020;Tinney & Sirohi 2018;Turhan 2026;Piccoli & Yim 2014;Yan 2024;Sodja 2014;Leng 2019;Intaratep 2016;Zawodny 2017;Lostaunau 2024;Podsędkowski 2020;Liben & Ludois 2021;Popișter 2025 | 见 A/B 文件 | 各节 | 已在 A/B 核对 |

*未核实事项汇总:5 寸/15 寸悬停转速精确值(E2-2);悬停差动转速分布(E2-3);折叠桨铰链间隙振动定量(E3-2);eVTOL 变桨产品谱系(E3-3);六步 vs FOC 市场占比(E4-1);换相纹波结构实测幅值(E5-4);拍频结构幅值(E5-5);油动多旋翼皮带减速一手数据(E1-3);Mini 2 桨尺寸与 rpm(E6-1);悬停 vs 前飞整机谱直接对比(E6-2)。*

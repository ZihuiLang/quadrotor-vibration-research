# G 机床与飞机舵面减振 — 文献调研(面向多旋翼振动链路的可移植方案)

> 调研日期:2026-12-18。检索工具:WebSearch + webReader(法规原文)。共发出 17 次检索 + 2 次原文抓取(FAA AC 25.629-1C 全文、eCFR 14 CFR 25.629 全文已核实)。定量数据以一手来源优先;未能核实的数值均标注"未核实"。
>
> 本报告对应链路:空气→桨叶→桨夹→电机转子→定子→电机座→机臂碳管→锁紧结构→中框连接件→中心板→臂间耦合→电池/脚架等大质量块。每节末尾给出"初步结论",文末给出 G6 可移植性映射表与图片素材线索表。

---

## G1 机床结构与结合部(Machine Tool Structure & Joints)

### G1.1 聚合物混凝土 / 人造花岗岩床身(Polymer Concrete / Mineral Casting)

机床行业用环氧树脂+花岗岩骨料浇注床身(商品名如 EPUMENT、Zanite),核心卖点就是阻尼:

- **阻尼倍数(相对灰铸铁)**:
  - MDPI Applied Sciences(2026,Berg 等,优化配比聚合物混凝土):振动阻尼为灰铸铁的 **6–10 倍**。[https://www.mdpi.com/2076-3417/16/11/5309](https://www.mdpi.com/2076-3417/16/11/5309)
  - 罗兹工业大学(矿物铸造机床床身综述):矿物铸造阻尼为铸铁 **4–7 倍**。[PDF](https://repozytorium.p.lodz.pl/bitstreams/d1ba6015-1c75-4718-8c11-ab72224cce22/download)
  - 行业资料(SimulCNC / Schneeberger / BaseTek / RAMPF):**4–10 倍**,取决于树脂与骨料配比;个别厂商口径高达 20–30 倍(测量方法不同,属上限口径)。[Schneeberger](https://www.schneeberger.com/en/us/products/mineral-casting)、[BaseTek](https://basetek.com)、[RAMPF](https://www.rampf-group.com/en/machine-beds/machine-component-materials)、[SimulCNC](https://simulcnc.com/knowledge/why-mineral-casting)
  - 综述:[Polymer Concretes for Machine Tool Structures – A Review (ResearchGate)](https://www.researchgate.net/publication/340593160_Polymer_Concretes_for_Machine_Tool_Structures_-A_Review)
- **绝对阻尼比值**:各来源多以"倍数"给出,未统一给出绝对 ζ(铸铁构件典型 ζ≈0.1% 量级、聚合物混凝土 ζ≈0.5–2% 量级为行业常识,**未核实到一手数值**)。
- 附加好处:热导率低(热稳定性好)、可浇注复杂内筋、化学稳定;代价:抗拉强度低、密度 ~2.2–2.4 g/cm³(与铝相近,未核实)。
- 性能对比表(mineral casting vs 铸铁 vs 天然花岗岩):[ResearchGate 表格](https://www.researchgate.net/figure/Comparison-of-the-properties-of-mineral-casting-cast-iron-and-natural-stone_tbl1_267382745)

### G1.2 砂 / 混凝土 / 颗粒填充结构(Filled Structures)

- **颗粒填充阻尼**:Wakasawa 等(2004)"用钢球填充提升机床结构阻尼容量",研究填充率、球径等参数对颗粒摩擦耗能的影响。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0890695504001166)
- **高阻尼聚合物混凝土填充**:Troncossi 等(2023,开放获取)将高阻尼聚合物混凝土作为**填充材料**注入现有结构以抑制机床振动——即"外壳受力、内芯耗能"。[HAL 开放 PDF](https://hal.science/hal-04166019v1/document)
- **砂/水泥填充腿**:Mahendrakumar 等用砂:水泥:水 = 2:1:0.45 填充焊接结构腿。[PDF](https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=162d7ce423412f782ef731715ea5c52bdba47eea)
- 实践共识(Practical Machinist / CNC Arena 论坛实测讨论):**砂填充阻尼优于混凝土**(颗粒间干摩擦耗能),混凝土主要贡献质量与刚度;Hardinge 等厂商在床身铸件内充填骨料。[论坛实测贴](https://www.hobby-machinist.com/threads/machine-tool-damping.114674)、[Sand Bagging the Milling Machine](https://www.glue-it.com/knowledge/sand-bagging-the-milling-machine)

### G1.3 螺栓结合面阻尼机理与建模(Bolted Joint Damping & Modeling)

- **关键数量级**:AIP Advances(2018,结合部不均匀分布动态建模)明确引用:**结合部刚度占整机刚度 60%–80%,整机阻尼的 90% 以上来自结合部**。[AIP Advances](https://pubs.aip.org/aip/adv/article/8/3/035116/22780/)——这是"减振要盯接口,不只盯材料"的直接依据。
- **建模方法**:
  - 虚拟材料假说(Virtual Material Hypothesis):Tian 等(2011,被引 216+),把结合面等效为均匀虚拟材料层。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0890695510002026)
  - 三维过渡界面单元模型:Lei 等(2022)。[MDPI Machines](https://www.mdpi.com/2075-1702/10/7/511)
  - 半解析结合面刚度模型:Ma 等(2023)。[Springer](https://link.springer.com/article/10.1007/s41871-023-00195-5)
  - 薄层单元/辨识:Imperial College《Handbook on Dynamics of Jointed Structures》。[PDF](https://www.imperial.ac.uk/media/imperial-college/research-centres-and-groups/dynamics/JointsC6Handbook3bUU.pdf)
  - 预紧分布对动态特性影响(非线性):[IOP 2024](https://iopscience.iop.org/article/10.1088/1742-6596/2819/1/012033/pdf)
- 机理:结合面阻尼来自微滑移(微观滑移)摩擦耗能——接触压力(预紧力)存在最优区间:过小出现间隙(free-play,刚度骤降),过大接触面完全粘死、微滑移消失、阻尼反而下降(与 G2.2 轴承预紧的权衡同构)。

### G1.4 动态刚度设计

机床的"动态刚度"= 静刚度 × (1+2iζ)... 工程上以动柔度(Receptance)峰值衡量;矿物铸造床身以"高材料阻尼 + 内筋一体化浇注"同时抬高刚度与阻尼(Schneeberger/RAMPF 技术页)。综述见上文 Polymer Concrete Review。

**G1 初步结论**:机床领域的核心经验是——①大质量基座用高阻尼材料(4–10× 铸铁);②空腔结构用颗粒/聚合物填充二次耗能;③**整机阻尼 90% 藏在结合部,预紧与界面处理比换材料更有效**。三者都能按"重量预算"缩放移植到多旋翼的中心板、电机座与卡箍环节(详见 G6)。

---

## G2 机床刀具/主轴(Boring Bar, Spindle & Chatter)

### G2.1 镗杆内置冲击阻尼器与调谐质量阻尼器(TMD / Impact Damper in Boring Bar)

深孔镗削是"细长悬臂 + 端部质量(刀头)"结构,与"机臂悬臂 + 端部电机+桨"**几何上完全同构**:

- **工业定量数据(Sandvik Coromant Silent Tools)**:
  - 实心钢镗杆悬伸极限 **3×D**,整体硬质合金 **5×D**;内置阻尼器(调谐质量块+阻尼介质)后钢制阻尼镗杆可达 **10×D**(>10×D 需硬质合金/重金属阻尼杆)。[Silent Tools 官方](https://www.sandvik.coromant.com/en-us/tools/silent-tools/what-is-silent-tools/silent-tools-turning)、[应用指南 PDF](https://boudrant.tn/wp-content/uploads/2025/09/Sandvik.pdf)
  - 同等悬伸下生产率提升:**短悬伸最高 +50%,长悬伸最高 +400%**(即振动受限工况被解除)。[官方数据](https://www.sandvik.coromant.com/en-us/tools/silent-tools/what-is-silent-tools/silent-tools-turning)
  - 厂商评级:阻尼镗杆常用 L/D 6–14(MAQAB/Cylon 行业口径)。
- **学术文献**:
  - van Zyl 等(2022)自适应 TMD 镗杆参数化设计(变工况调谐)。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1755581722001110)
  - Etxebeste 等(2026)大直径(>200 mm、L/D 至 14)镗杆 TMD 缩放方法。[PDF](https://www.scientific.net/DDF.450.71.pdf)
  - Guan 等(2025)可调动力吸振器装于**刀尖附近**最有效。[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11943975)
  - Sørby:阻尼刀柄设计与优化(经典)。[PDF](https://access.portico.org/Portico/show?viewFile=pdf&auId=phx34dxjdh4)
  - 主动 TMD 抑颤(MDPI Drones 2025,含最优调谐频率比/阻尼比推导)。[MDPI](https://www.mdpi.com/2504-4494/10/9/354)
- 设计要点:质量比 μ≈2–10% 模态质量;调谐至悬臂一阶弯曲;阻尼介质(油膜/橡胶/颗粒)提供宽带;对变工况用自适应或多失谐单元。

### G2.2 主轴轴承预紧与阻尼(Bearing Preload)

- Ozturk 等(CIRP Annals 2012,被引 88+):**增大轴承预紧 → 主轴动态刚度↑、颤振稳定极限↑**;但温升↑。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0007850612001369)
- 反向权衡:预紧↑使轴承**阻尼比下降**(接触滑移被抑制),对某些模态不利。[Scholarly.org](https://scholarly.org/pdf/display/variation-of-the-dynamic-characteristics-of-a-spindle-with-the-change-of-bearing-preload)
- 工程口径:预紧不足→径向游隙→跳动与颤振;过预紧→发热、寿命降。[CTE](https://ctemag.com/articles/spindle-bearing-preload-increases-stiffness)
- 结论范式:**"刚度—阻尼—发热"三角权衡,存在与工况匹配的最优预紧窗口**。

### G2.3 颤振稳定性叶瓣图(Stability Lobe Diagram, SLD)——转速规划避振

再生颤振与结构模态相互作用,切削稳定极限随主轴转速呈"叶瓣"状起伏:

- 经典文献:Altintas & Weck 等《Chatter Stability of Machining Operations》(献给 S.A. Tobias),特征值问题给出各转速下的稳定切深。[MIT 镜像 PDF](https://academy.cba.mit.edu/classes/computer_machining/chatter.pdf)
- 工程应用:按 SLD **选择主轴转速落在叶瓣之间的稳定谷/峰**,可在更高切深下无颤振——即"不改结构、不改刚度,纯靠转速规划避开共振耦合"。[CTE Magazine 实操指南](https://ctemag.com/articles/using-stability-lobe-diagrams-to-control-chatter)
- 在线学习 SLD(自动化方向):Friedrich 等(2018)。[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2212827117311575)
- 低速段还有过程阻尼(process damping)加分项:[MDPI Machines 2025](https://www.mdpi.com/2075-1702/13/2/96)
- 类比要点:SLD 的横轴是转速、纵轴是激励强度(切深);多旋翼的对应物是 **电机转速 × 桨叶数 = 桨叶通过频率 BPF 与机架模态的耦合图(Campbell 图)**——在飞控里设"禁速带"即可复刻这套思想(见 G6)。

**G2 初步结论**:镗杆 TMD 证明"悬臂内腔藏一个 5–10% 质量比的调谐质量块"能把悬伸能力翻 2–3 倍;SLD 证明"激励频率规划"是零重量代价的一线避振手段;轴承预紧给出"刚度—阻尼—发热"必须联合优化的范式。三项均可直接映射到机臂/电机/飞控(见 G6)。

---

## G3 主动减振(Active Vibration Control in Machine Tools)

### G3.1 主动磁轴承(AMB)

- ASME JDSMC:AMB 支承主轴的主动控制(AMB 本身开环不稳定,靠控制闭环稳定并注入阻尼)。[ASME](https://asmedigitalcollection.asme.org/dynamicsystems/article/137/11/111003/370624/)
- 用 μ-综合 + 自适应滤波在电机主轴内以 AMB 主动抑制颤振(并与压电方案对比)。[ResearchGate](https://www.researchgate.net/publication/200613966_Active_Damping_of_Chatter_Vibrations_with_an_Active_Magnetic_Bearing_in_a)
- 磁-滚珠混合轴承主动抑振(Nature Scientific Reports 2026)。[Nature](https://www.nature.com/articles/s41598-026-56333-8)
- 商用:KEBA KeSpin 磁悬浮主轴(五平面微动)。[KEBA](https://www.keba.com/en/industrial-automation/products/spindles/magnetic-bearing-spindles/magnetic-bearing-spindles-overview)
- 多相主轴电机直接注入主动阻尼(把作动器与驱动合一)。[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0007850626001289)

### G3.2 压电作动器加持刀柄/主轴

- Li 等(MSSP 2021,被引 69+):**压电作动器嵌入刀柄** + 模糊控制抑颤。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327020305768)
- 电磁主动刀柄(低切深工况):[MDPI Micromachines 2025](https://www.mdpi.com/2072-666x/16/3/257)
- 早期压电陶瓷刀杆主动控制(ASME DETC99)。[PDF](https://ebooks.asmedigitalcollection.asme.org/IDETC-CIE/proceedings-pdf/DETC99/80395/2675/6630589/2675_1_detc99-vib-8307.pdf)
- 薄壁件主动支撑夹具(压电+涡流传感器):[SAGE 2023](https://journals.sagepub.com/doi/10.1177/10775463231161389)
- 注:具体减振 dB/幅值下降百分比各文献不一,**未核实到统一数量级**(常见口径为颤振稳定极限提高数倍,非 dB)。

### G3.3 主动隔振地基(Active Foundation Isolation)

- Wang 等(CIRP 2019,被引 100+):超精密机床低频微振动主动控制。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0890695518308472)
- 高精度设备主动隔振综述:望远镜/对撞机级。[ResearchGate](https://www.researchgate.net/publication/48410606_Active_vibration_isolation_of_high_precision_machines)
- 工业地基隔振(被动+主动):Bilz、AirLoc、Farrat、Fabreeka、Unisorb。[Bilz](https://www.bilz.ag/en/solutions/foundation-isolation)、[Farrat 技术指南 PDF](https://farrat.com/wp-content/uploads/2023/04/IVC-TG-Isolated-Foundations-24a.pdf)、[Fabreeka 理论 PDF](https://www.fabreeka.com/wp-content/uploads/2025/08/Fabreeka-Foundation-Theory_1216.pdf)
- 设计范式:**外围大质量块 + 低固有频率支承**保护核心精度件;精密设备与地面振动双向解耦。

**G3 初步结论**:主动减振的机床经验是"作动器尽量靠近振源、驱动器兼作作动器(多相电机/AMB)、传感-作动同位控制";对多旋翼而言,直接搬 AMB/压电不现实(重量/能耗),但"**电机绕组本身注入阻尼电流**"与"**IMU/载荷主动隔振平台**"是可缩放的形态(见 G6)。

---

## G4 飞机舵面(Control Surface:Mass Balance, Buzz/LCO, Free-play)

### G4.1 舵面颤振与质量配平(Mass Balance)

- 原理:把舵面质心(CG)移到铰链线上或之前(常 100%+ 过平衡),切断"惯性耦合→气动力反馈"的颤振回路;FAA 明确"颤振速度主要由配重及其分布决定"。[FAA AC 23.629-1B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC23-629-1b.pdf)
- EAA 实操指南(引用 Regier):配重需承受 **36 g** 法向过载(轻型机口径)。[EAA](https://www.eaa.org/eaa/aircraft-building/builderresources/while-youre-building/building-articles/control-systems/how-to-mass-balance-control-surfaces)
- 定量条款(运输类,一手):FAA AC 25.629-1C(2024)7.1.4.2:配重及其支撑按 **100 g(垂直舵面方向)/30 g(沿铰线)/30 g(舵面内法向)** 极限加速度核实;**配重-支臂-舵面之间不允许 free-play**;给出维修/喷漆后的不平衡公差要求,并要求避免后缘积水/积冰/积污(会改变质量分布)。[AC 25.629-1C 全文](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25.629-1C.pdf)
- 理论与试验:[Raptor Scientific (Boynton)《Mass Balancing of Aircraft Control Surfaces》](https://raptor-scientific.com/content/uploads/2020/10/Control_Surfaces.pdf)(含简化二元翼-副翼颤振分析)。

### G4.2 嗡鸣(Buzz)/极限环振荡(LCO)与 Free-play 非线性

- Free-play(间隙/游隙)是舵面最主要的结构非线性:等效为"中段零刚度"的双线性弹簧,使线性稳定的系统在小幅下出现 LCO(嗡鸣)。代表文献:
  - He 等(J. Fluids & Structures 2016):跨声速舵面嗡鸣 LCO,free-play 改变小幅稳定性。[ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0889974615002819)
  - AIAA:LCO 导致滑动磨损→free-play 随服役**增长**的正反馈。[AIAA](https://arc.aiaa.org/doi/10.2514/1.C035438)
  - NATO STO 专门报告:《Limit Cycle Oscillation on Control Surfaces Due to Freeplay》。[NATO STO](https://www.sto.nato.int/document/limit-cycle-oscillation-on-control-surfaces-due-to-freeplay)
  - 预测方法(等效线性化/描述函数):[METU 论文](https://open.metu.edu.tr/bitstream/handle/11511/107770/Murat_Aydin_Masters_Thesis.pdf)、[Politecnico di Milano 论文](https://www.politesi.polimi.it/retrieve/de869937-e944-4d77-8275-5c8fe1ca0875/Limit_cycle_oscillations_due_to_control_surface_freeplay_analysis_methods_and_physical_insights.pdf)
- **适航对 free-play 的处理(一手核实)**:
  - AC 25.629-1C §6.3.4:申请人可将 free-play 作为**刚度变化**纳入颤振分析,据此为作动器、铰链轴承、发动机安装等设定**磨损极限**——即"间隙=刚度退化,用 V-g 分析定容差"。
  - §7.1.4.3(被动颤振阻尼器):阻尼器+支撑结构的**合成 free-play** 必须计入;须考虑任一阻尼器单点失效;须验证阻尼器在颤振频率处的安装阻抗;阻尼器用于防 buzz 与作动系统失效后的兜底。
  - 具体数值公差(如 mm/°):条例不设统一数值,按机型由刚度退化分析确定;MIL-A-8870C(军用规范)存在但全文本次未能获取,数值条款**未核实**。[everyspec 索引](https://everyspec.com/MIL-SPECS/MIL-SPECS-MIL-A/MIL-A-8870C_6746)

### G4.3 作动器刚度贡献与系统级要求(一手核实)

- 14 CFR 25.629(d)(9) + AC 25.629-1C §6.3.3:当气弹稳定性**依赖飞控系统刚度/阻尼**时,作动系统必须在多种故障组合下持续提供最低刚度/阻尼(双液压/双电气失效等)。
- 结构阻尼基准:AC 25.629-1C §7.1.3:颤振分析默认结构阻尼 **g=0.03(即 1.5% 临界粘性阻尼)**;最低可接受线 0.02(**1.0%**)且任何显著模态不得在 1.15 VD 前穿越零阻尼线。
- 伺服气弹(ASE)裕度:任一控制回路需 **≥6 dB 增益裕度、±60° 相位裕度**(至 VD/MD)。
- 包线余量:名义工况需在 VD/MD 基础上 **+15% 当量空速** 内无气弹不稳定;须评估"任何产生显著动力的螺旋桨或**旋转装置**的 whirl 模态"(§25.629(a))——发动机安装刚度下降是 whirl 颤振的关键故障模式(AC §7.1.4.6)。
- 条例原文:[eCFR 14 CFR 25.629](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-25/subpart-D/subject-group-ECFRff93ea3edba9270/section-25.629)

**G4 初步结论**:舵面领域三条铁律可直接搬给多旋翼:①**质量配平切断惯性-气动耦合**(桨夹/折叠桨/云台的 CG 管理);②**间隙=刚度退化=LCO 之源**,必须设制造公差+磨损极限并用"等效刚度折减"做稳定性核算;③**控制系统刚度是颤振链的一环**,须给飞控-结构耦合留 6 dB/60° 级裕度(即 IMU 陷波/相位设计)。1.5% 临界阻尼是运输机结构阻尼的工程默认值,可作为多旋翼整机模态阻尼的参照下限。

---

## G5 固定翼机体(Airframe:Engine Isolation & Mass Exploitation)

### G5.1 发动机-机身隔振

- 活塞飞机:每台发动机 4 个隔振器(橡胶硫化-金属骨架,中心粘结式),发动机全部载荷经悬置传递并隔离曲轴/螺旋桨激励。[KADEX/Barry Controls 应用说明 PDF](https://kadexaero.com/wp-content/uploads/KADEX-Barry-Engine-Mounts-94016-02-Application-Sheet-1-1.pdf)、[Angad Aviation 选型指南](https://angadaviation.com/blog/aircraft-vibration-isolators-explained)
- 航空级产品:Hutchinson(硅橡胶配方,宽温域、共振通过性好)、Parker NVH、GMT、Enidine。[Hutchinson](https://hutchinsonai.com/hutchinson-vibration-isolators-for-aerospace-and-defense)、[GMT](https://www.gmtrubber.com/products/aerospace-mounts)
- 定量设计目标(悬置固有频率 vs 发火频率的具体数值):公开网页未给出,**未核实**;通行工程规则是悬置系统固有频率远低于主要激励频率以获得高透射衰减(定性共识)。
- 25.629(d)(4) 把"发动机支撑结构单点失效"列为必须评估的故障——隔振设计必须与气弹稳定性联合考虑,不能一味做软(同 G4.3 whirl 颤振条款)。

### G5.2 燃油/设备质量块的动力学利用

- 燃油晃动增阻尼:Constantin 等(MDPI Applied Sciences 2022):缩比机翼油箱试验证明**燃油-结构动力交互可净增结构阻尼**(晃动液体充当耗能器)。[MDPI](https://www.mdpi.com/2076-3417/12/15/7860)
- 基础阻尼律:NASA(Cole,1966)晃动阻尼与 Cauchy 数的幂律关系(晃动阻尼器设计基石)。[NASA NTRS PDF](https://ntrs.nasa.gov/api/citations/19660008373/downloads/19660008373.pdf)
- 垂直晃动对 SDOF 系统的阻尼(把容器视为 TMD):[Bristol 大学 PDF](https://research-information.bris.ac.uk/ws/files/255364179/Analysis_of_Damping_From_Vertical_Sloshing_in_a_SDOF_System_accepted_clean_version.pdf)(文中亦指出 TMD 在民用飞机上用于发动机振动/噪声降低)
- 现状:晃动尚未被用于载荷减缓(建模工具不成熟,AST 2023)。[摘要](https://ui.adsabs.harvard.edu/abs/2023AeST..14008450C/abstract)
- 监管思想:25.629(d)(1)/AC 6.2.1.1 要求覆盖**临界燃油装载状态(含零油)**——即"质量块位置/油量变化必须纳入模态与稳定性评估",电池同理。

**G5 初步结论**:固定翼的经验是"振源(发动机)用低频软悬置隔离、机内液体/质量块可当耗能器、但所有软连接必须过气弹稳定性检查"。多旋翼的电池(占起飞重量 20–40%)天然是最大"燃油箱":其安装刚度/间隙既是模态参数又是潜在阻尼源,且必须按"满电/亏电、有/无载荷"逐状态评估。

---

## G6 可移植性映射表(核心交付:机床/飞机 → 四旋翼链路)

| # | 来源方案(定量) | 四旋翼链路环节 | 具体做法 | 约束(重量/尺寸/带宽) | 类比逻辑与预期效果 |
|---|---|---|---|---|---|
| 1 | 聚合物混凝土床身,阻尼=铸铁 4–10×(G1.1) | **中心板/中框连接件**(非旋转载荷路径) | 环氧花岗岩/高阻尼环氧灌注重心区;或 3D 打印晶格+灌注;中心板贴阻尼约束层 | 密度 ~2.2–2.4 g/cm³(≈铝),只宜用于本来就压舱的中心板;电机座忌(悬臂端质量) | 机床床身=机的"中心板":大质量高阻尼基座抬高整机模态阻尼;预期整机一阶模态 ζ 从 ~1% 提到 2–5%(定性推断,**未核实**) |
| 2 | 砂/颗粒填充(砂>混凝土,颗粒摩擦耗能)(G1.2) | **机臂碳管内腔**(中段,避开端部) | 碳管中段灌微珠/砂+端塞,或充 EPS 珠+阻尼油 | 悬臂质量↑→固有频率↓;只灌中段(模态腹点非端点),增重每臂 5–15 g | 空腔悬臂内颗粒摩擦耗能;机床立柱实践直接可搬;对二阶模态阻尼增益明显 |
| 3 | **结合部贡献整机阻尼 >90%、刚度 60–80%**(G1.3) | **桨夹-电机、电机座-碳管、锁紧结构、中框连接件**(链路的全部螺栓接口) | ①预紧力设为"最大阻尼窗口"(非越紧越好);②界面加阻尼垫圈/厌氧胶/粘弹性垫;③建模用虚拟材料/薄层单元 | 零增重;需逐接口做预紧扫频试验 | 微滑移摩擦是最大阻尼源;预紧不足→free-play(见 #10),过紧→阻尼下降(与轴承预紧同构) |
| 4 | **镗杆 TMD/阻尼镗杆:3–5×D→10×D+,长悬伸生产率 +400%**(G2.1) | **机臂碳管内嵌 TMD**(调谐至机臂一阶弯曲) | 碳管内放质量块(模态质量 5–10%,约 10–30 g)+橡胶簧+油膜;位置靠近**电机端**(模态腹点,对应"刀尖附近最有效") | 带宽窄:多转速/变载荷工况需失谐双 TMD 或改颗粒阻尼(免调谐);增加臂端集中质量需重新核对挥舞频率 | 机臂=镗杆(悬臂+端部质量);TMD 把该阶模态峰值压低数倍(镗杆工业数据背书);是"长机臂/折叠臂"的最直接解法 |
| 5 | **颤振稳定性叶瓣图:转速规划避开共振耦合**(G2.3) | **飞控转速禁区**(空气→桨叶→机架整链) | 测整机 Campbell 图(各模态频率 vs 转速),标出 BPF=n桨叶×转频 及其谐波与结构模态的交点,飞控设"禁速带"并跳转;改变桨叶数=改变激励阶次(≈改变铣刀齿数) | 零增重、纯软件;四桨转速错开会增噪声/功耗;对悬停(转速恒定)收益最大;机动时转速瞬态穿越禁区需限速率 | SLD 思想:不改结构,让激励频率与模态失谐;机床百年实践证明其为一等公民避振手段 |
| 6 | 轴承预紧"刚度↑阻尼↓发热↑"权衡(G2.2) | **电机轴承选型/预紧**(电机转子-轴承) | 径向游隙选 C0 而非 C3(消间隙=消 free-play);预紧垫圈适度;温升监测 | 轻载电机预紧空间小;过预紧增摩擦损耗 | 同一个"刚度-阻尼-发热"三角;无人机电机首要目标是**消间隙**(防 #10 的 LCO),阻尼其次 |
| 7 | AMB/多相电机主动阻尼(作动器=驱动器)(G3.1) | **电机绕组注入阻尼电流**(电机-机臂环节) | 用现有电机绕组做电磁阻尼器(主动短路/阻尼电流环),抑制定子-机臂传递的窄带振动 | 需电机驱动改造与 IMU/加速度计反馈;带宽受 PWM 限制(数百 Hz 可行);零机械增重 | 机床经验"作动器尽量近振源、驱动兼作动器"的极限缩放;与 #5 转速禁区互补 |
| 8 | 压电主动刀柄/主动地基(G3.2/G3.3) | **电池/云台/IMU 的主动隔振平台**(电池、脚架等大质量块) | 音圈/压电主动隔振垫托电池与航电;传感-作动同位 | 增重(作动器 10–50 g)与功耗;带宽 1–200 Hz(低频体模态) | 保护 IMU/载荷(=机床保护精密主轴);市面上已有载荷主动隔振产品形态 |
| 9 | 舵面质量配平:CG 移到铰链前,配重 100 g/30 g 过载核实(G4.1) | **桨夹/折叠桨铰链/云台配重**(桨叶-桨夹环节) | 桨夹对称设计、折叠桨铰链加配平片,使桨-桨夹总成 CG 在转轴上;云台严格静平衡 | 配平质量会增大转动惯量(电机扭矩需求↑),需折中 | 切断"惯性耦合→气动力反馈"回路;对折叠桨的挥舞-摆振耦合嗡鸣尤其有效 |
| 10 | **free-play=刚度退化→LCO/buzz;适航按磨损极限管理**(G4.2) | **全部连接间隙**:桨夹螺钉、折叠桨铰链、电机轴-轴承游隙、碳管卡箍、电池卡扣 | ①制造公差表(逐接口规定最大间隙);②维护规程定期测间隙(磨损=间隙增长正反馈);③分析上把间隙折算为刚度折减做模态核算 | 零增重;需要检测工装 | 无人机"异常噪声/抖动随使用变差"多半是间隙增长(与 AIAA 磨损-LCO 论文同构);25.629 方法论直接照搬 |
| 11 | 舵面被动颤振阻尼器(计入阻尼器+支撑合成 free-play、单点失效兜底)(G4.3) | **折叠桨铰链/变距机构加粘弹性阻尼套**(桨叶环节) | 铰链内衬粘弹性套筒提供角向阻尼 | 增重极小;粘弹性温漂需注意 | 防作动(挥舞)失效后的自持振荡;适航"兜底阻尼"思想 |
| 12 | 发动机橡胶悬置(4 点弹性安装)(G5.1) | **电机座弹性安装**(电机座-碳管环节) | 电机与臂间加三向解耦硅橡胶垫,fn 设计远离 BPF(如 BPF 200–400 Hz 时 fn 取 30–80 Hz) | **与姿态控制刚度冲突**:电机推力方向刚度不能软;只能对切向/滚转自由度局部解耦;须复核 25.629 式 whirl 条款(安装刚度↓→旋涡不稳) | 活塞机经验"振源隔离"部分可行:对竖直轴电机,机臂弯曲方向的柔度收益最大 |
| 13 | 燃油晃动=免费阻尼器;TMD 用于民航发动机振动(G5.2) | **电池柔性安装**(电池大质量块环节) | 电池带宽绑带+缓冲垫形成"类液体质量块",耗散臂间耦合振动;刻意覆盖"满电/亏电/前后配重"全部状态做模态评估 | 几乎零增重;电池晃动会污染 IMU,需贴 IMU 与电池解耦 | 大质量块的柔度+耗能=宽带吸振器;25.629(d)(1)"临界燃油装载"思想=必须按最差电池状态核算 |
| 14 | 结构阻尼基准 g=0.03(1.5% 临界)、ASE 裕度 6 dB/±60°(G4.3) | **整机验收指标/飞控滤波器设计** | 把"各阶模态 ζ≥1%"设为结构与装配验收线;飞控姿态回路对结构模态留 6 dB/60° 裕度(陷波滤波器+相位检查) | 纯设计/验证成本 | 用运输机气弹的量化验收框架管理"飞控-结构耦合"(多旋翼的 ASE 问题即姿态环激发机臂模态) |

**优先级建议**(重量代价从小到大):#5 转速禁区(0 g)→ #3 结合面预紧与阻尼垫(≈0 g)→ #10 间隙公差(0 g)→ #14 裕度验收(0 g)→ #2 颗粒填充(5–15 g/臂)→ #4 机臂 TMD(10–30 g/臂)→ #9 配平(10–50 g)→ #8 主动隔振(10–50 g)→ #1 中心板高阻尼材料(百克级)→ #12 电机弹性安装(需与控制联合设计)。

---

## 图片素材线索表(供报告/汇报配图)

| 主题 | 素材来源(开放获取) | 说明 |
|---|---|---|
| 阻尼镗杆/TMD 内部结构剖面图 | [Sandvik Silent Tools 应用指南 PDF](https://boudrant.tn/wp-content/uploads/2025/09/Sandvik.pdf)、[官网](https://www.sandvik.coromant.com/en-us/tools/silent-tools/what-is-silent-tools/silent-tools-turning) | 调谐质量块在悬臂内腔的安装方式,可直接类比机臂内嵌 TMD 示意 |
| 稳定性叶瓣图(SLD) | [CTE Magazine](https://ctemag.com/articles/using-stability-lobe-diagrams-to-control-chatter)、[Altintas/Weck 论文 PDF](https://academy.cba.mit.edu/classes/computer_machining/chatter.pdf) | 转速-稳定极限叶瓣图,配 G2.3/映射 #5 |
| V-g(阻尼-速度)图与 1.5% 阻尼判据 | [AC 25.629-1C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25.629-1C.pdf) Figures 3–5 | FAA 官方图,含 g=0.03 线、15% 速度余量 |
| 舵面质量配平示意 | [EAA 指南](https://www.eaa.org/eaa/aircraft-building/builderresources/while-youre-building/building-articles/control-systems/how-to-mass-balance-control-surfaces)、[Raptor Scientific PDF](https://raptor-scientific.com/content/uploads/2020/10/Control_Surfaces.pdf) | CG-铰线关系图、配重布置 |
| free-play 双线性刚度与 LCO 相图 | [METU 论文](https://open.metu.edu.tr/bitstream/handle/11511/107770/Murat_Aydin_Masters_Thesis.pdf)、[Polimi 论文](https://www.politesi.polimi.it/retrieve/de869937-e944-4d77-8275-5c8fe1ca0875/Limit_cycle_oscillations_due_to_control_surface_freeplay_analysis_methods_and_physical_insights.pdf) | 间隙非线性模型与极限环 |
| 聚合物混凝土床身与性能对比 | [性能对比表(ResearchGate)](https://www.researchgate.net/figure/Comparison-of-the-properties-of-mineral-casting-cast-iron-and-natural-stone_tbl1_267382745)、[Schneeberger](https://www.schneeberger.com/en/us/products/mineral-casting)、[BaseTek](https://basetek.com) | 材料对比表、浇注床身实例照片 |
| 螺栓结合部模型(虚拟材料/三维界面单元) | [MDPI Machines 2022](https://www.mdpi.com/2075-1702/10/7/511)、[Imperial Handbook](https://www.imperial.ac.uk/media/imperial-college/research-centres-and-groups/dynamics/JointsC6Handbook3bUU.pdf) | 结合部等效模型示意 |
| 主动 TMD/压电抑振系统架构 | [MDPI Drones 2025](https://www.mdpi.com/2504-4494/10/9/354)、[MDPI Micromachines 2025](https://www.mdpi.com/2072-666x/16/3/257) | 传感-控制器-作动器闭环框图 |
| 燃油晃动-机翼耦合试验 | [MDPI 2022](https://www.mdpi.com/2076-3417/12/15/7860) | 缩比油箱机翼试验装置与阻尼曲线 |
| 发动机悬置隔振器 | [KADEX/Barry PDF](https://kadexaero.com/wp-content/uploads/KADEX-Barry-Engine-Mounts-94016-02-Application-Sheet-1-1.pdf)、[Hutchinson](https://hutchinsonai.com/hutchinson-vibration-isolators-for-aerospace-and-defense) | 4 点悬置布置、中心粘结隔振器结构 |
| 14 CFR 25.629 条文截图 | [eCFR](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-25/subpart-D/subject-group-ECFRff93ea3edba9270/section-25.629) | whirl 模态/旋转装置条款,可用于"旋翼亦是旋转装置"论证 |

---

## 附:检索记录

- WebSearch 17 次(G1×5、G2×4、G3×3、G4×3、G5×2,含 2 次限流重试);webReader 原文抓取 2 次(eCFR 25.629、FAA AC 25.629-1C,均为一手法规文本);另有 2 次域名受限的抓取未成功。
- 未能核实项汇总:①聚合物混凝土绝对阻尼比 ζ 数值(仅有 4–10× 相对值);②MIL-A-8870C 的 free-play 具体公差数值;③发动机悬置固有频率设计值;④压电主动减振的 dB 衰减统一口径。以上均已标注。

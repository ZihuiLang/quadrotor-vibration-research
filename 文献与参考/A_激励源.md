# A. 激励源:四旋翼无人机振动从哪里来、频率成分与量级

> 文献调研范围:四旋翼/多旋翼无人机振动**激励源**(输入端),对应研究问题拆分中的 A1–A5。
> 检索时间:2026-12-13;检索工具:WebSearch + 网页阅读器(直接打开论文 PDF/官方页面核对)。
> 收录标准:2014–2026 年,一手学术来源(AIAA、Nature/Sci. Data、Physics of Fluids、AIAA Journal、RSS/IEEE、MDPI、ISMA 会议等),共 17 篇独立文献。所有条目均经检索确认真实存在,并尽可能打开了原文核对定量数据。
> 与本地资料的关系:al-Haddad et al. 2025 (Scientific Data 12:1383) 悬停振动数据集可直接用于 A1 的 1/rev 频谱验证;Xu et al. 2026 (J. Phys.: Conf. Ser. 3254 032049) 的机架模态/避频工作属于 B 域(传递路径),本文件不重复调研。

---

## A1 桨叶质量不平衡/气动不平衡产生的 1/rev(每转一次)激励

### A1-1 Vibration analysis of a UAV multirotor frame
- **作者/年份/出处**:J. Verbeke, S. Debruyne,ISMA2016 国际噪声与振动工程会议(Leuven, KU Leuven),2016。
- **链接**:https://past.isma-isaac.be/downloads/isma2016/papers/isma2016_0797.pdf
- **核心发现**:用两个力传感器在 200–14500 rpm 范围内实测电机-螺旋桨单元的轴向与径向振动力。**无桨时电机自身力水平很低,桨叶是轴向与径向振动的首要来源**。8 英寸塑料桨的径向振动合力幅值从 500 rpm 的 **0.1 N 增长到 4000 rpm 的 5.9 N**,且**力幅与转速近似成二次方关系——这正是质量不平衡(离心力 ∝ Ω²)的判据**。10 英寸桨在 5160 rpm(旋转频率 86 Hz)下谱线集中于转频及其倍频。该文还测得六旋翼整机机架前 7 阶模态 86/93/106/120/312/339/672 Hz,指出 6 个动力单元转速各不相同、相互相位随机。

### A1-2 Vibration-Based Propeller Fault Diagnosis for Multicopters
- **作者/年份/出处**:B. Ghalamchi, M. W. Mueller,IEEE International Conference on Unmanned Aircraft Systems (ICUAS),2018(期刊扩展版:Ghalamchi, Jia & Mueller, IEEE/ASME Trans. Mechatronics 25(1), 2020)。
- **链接**:https://ieeexplore.ieee.org/document/8453400 ;PDF:https://hiperlab.berkeley.edu/wp-content/uploads/2018/05/2018_Vibration-basedPropellerFault.pdf
- **核心发现**:在 44.5 g 微型四旋翼上仅用机载加速度计做谱分析定位损坏桨。人为去除桨缘质量制造不平衡:**不平衡量仅 0.005 g(桨总质量 0.35 g 的 <2%)、半径 32.5 mm**。损伤桨在谱上产生**位于该电机旋转频率处的清晰 1P 峰**(实验中 231 Hz 与 245 Hz,对应机动中不同电机转速),不平衡离心力按 f = m·r·ω² 作用于机架。利用四个方向飞行段中各电机转速差异即可隔离故障桨。这从机理与实验上确认:1/rev 是不平衡的主导谱线,量级随 ω² 增长,即使 <2% 的质量缺陷也可测。

### A1-3 Wind Tunnel Investigation of Transient Propeller Loads for Non-Axial Inflow Conditions
- **作者/年份/出处**:C. Moreira, N. Herzog, C. Breitsamter,Aerospace 11(4):274,MDPI,2024。
- **DOI**:10.3390/aerospace11040274
- **核心发现**:457 mm 桨(2/3/4/5 叶)在风洞中以 3000 Hz 采样测瞬态载荷。**静态(轴向)条件下,载荷谱的主导频率是 1P(每转一次),作者将其归因于桨的不平衡**;而在非轴向入流下主导成分转为 BPF 及其谐波(见 A5-3)。这为区分"不平衡 1P"与"气动 N/rev"提供了同一试验台上的直接对照:1P 在均匀轴入流下依然存在,是质量不平衡的指纹。

### 对该子问题的初步结论
- **频率特征**:桨叶质量不平衡产生严格的 1/rev(转频)激励,径向(旋转平面内)离心力方向,同时经桨毂传递形成机架交变力与力矩;2/rev 等低阶谐波也可能出现(工程诊断经验中不平衡常伴随 1× 与 2× 转频谱峰,后者幅值一般远小于 1×;未找到专门量化 2/rev 与 1/rev 幅值比的一手文献)。
- **量级特征**:交变力幅值 ∝ 不平衡量 × Ω²,即**随转速平方增长**——这解释了高转速大桨四旋翼的严重低频振动。定量锚点:普通商品 8 英寸塑料桨 0.1 N(500 rpm)→ 5.9 N(4000 rpm);微型四旋翼上 0.005 g·32.5 mm 的微小不平衡即可在 230–245 Hz 处产生清晰可测的加速度峰。
- **与直升机对比的关键点**(供 C 域展开):直升机对 1P 的经典处理是桨毂铰链/阻尼器吸收 + 地面/空中动平衡配重,而四旋翼的刚性直连桨毂使 1P 离心力几乎不衰减地传入机臂;且商品塑料桨出厂不平衡量差异大、无逐桨动平衡工序(Verbeke 2016 对"标准塑料桨"的实测即为佐证)。
- 与用户已有 al-Haddad 2025 数据集直接衔接:健康 vs 轻微/严重不平衡工况的三轴谱中,1P 峰幅值差即为本子问题的直接实验证据。

---

## A2 多旋翼之间的气动干扰(尾流相互作用 / rotor-rotor interaction)产生的载荷波动

### A2-1 An Experimental Investigation on Rotor-to-Rotor Interactions of Small UAV Propellers
- **作者/年份/出处**:W. Zhou, Z. Ning, H. Li, H. Hu(Iowa State University),AIAA Applied Aerodynamics Conference(AIAA Aviation 2017),论文号 AIAA 2017-3744。
- **DOI**:10.2514/6.2017-3744
- **核心发现**:对 DJI 9443(9.4 英寸两叶桨,4860 rpm,弦长雷诺数 Re_c ≈ 6×10⁴)侧向并列双旋翼做天平测力 + 高分辨率 PIV。桨尖间距缩小到 0.05D 时,**平均推力下降约 3–4%,同时噪声增加约 3 dB(源于非定常载荷)**;PIV 显示两桨之间形成强上洗流与尾流掺混区,桨叶每次扫过该区载荷骤降。**推力波动(标准差)随间距减小急剧增大**——这是四旋翼"旋翼-旋翼干扰产生交变载荷"最直接的实验证据。

### A2-2 High-fidelity Modeling of Multirotor Aerodynamic Interactions for Aircraft Design
- **作者/年份/出处**:E. J. Alvarez, A. Ning(BYU),AIAA Journal 58(3),2020。
- **DOI**:10.2514/1.J059178(preprint:http://flowlab.groups.et.byu.net/preprints/Alvarez2020.pdf)
- **核心发现**:用粘性涡粒子法(VPM)复现 Zhou et al. 2017 实验:单旋翼悬停平均推力系数误差仅 0.5%(CT=0.1013 vs 实验 0.1007),但**实验测得的单旋翼推力波动(标准差 0.008,约 8% CT)显著高于仿真(0.001)**,提示试验台机械振动/不平衡叠加。双旋翼归一化计算表明:**桨尖间距从 1D 缩到 0.05–0.2D 时,推力波动可达孤立旋翼的 2–4 倍**。机理结论:两桨间诱导上洗是载荷下降主因,每次桨叶穿过掺混区产生一次载荷骤变——即周期性的 N/rev 载荷调制。

### A2-3 Rotor-on-Rotor Aeroacoustic Interactions of Multirotor in Hover
- **作者/年份/出处**:E. J. Alvarez, A. Schenk, T. Critchfield, A. Ning,Vertical Flight Society 76th Annual Forum,2020。
- **链接**:https://scholarsarchive.byu.edu/cgi/viewcontent.cgi?article=4973&context=facpub
- **核心发现**:URANS 与 VPM 对比 + 声学类比(FW-H),DJI 9443 桨、4860 rpm(叶尖马赫数约 0.18)。**桨尖间距减小使旋翼上方/下方噪声增加约 7 dBA;前后(下游)错开布置可降低约 4 dBA**。噪声增加源于非定常载荷噪声(loading noise)而非厚度噪声,且**减轻叶尖载荷并不能缓解干扰**——说明干扰载荷源于整体尾流掺混而非叶尖局部。声学量级(3–7 dBA)是非定常气动载荷强度的间接指标。

### A2-4 Rotor interactional effects on aerodynamic and noise characteristics of a small multirotor unmanned aerial vehicle
- **作者/年份/出处**:Hakjin Lee, Duck-Joo Lee(KAIST),Physics of Fluids 32, 047107,2020。
- **DOI**:10.1063/1.5142833
- **核心发现**:DJI Phantom 2 整机四旋翼(DJI 9443 桨,5400 rpm 悬停,Re_c 4×10⁴–3.1×10⁵)非线性涡格法+涡粒子法仿真,间距从 0.2D 扫到 1.0D。**间距 0.2D 时每副旋翼平均推力下降 7.93%,0.3D 时 5.91%;≥0.75D 时干扰基本消失**。时间历程显示悬停状态下推力系数剧烈波动,机理为**桨叶-尾流相互作用具有 N 次/转(N = 叶片数,两叶桨即 2/rev)的周期性**;相邻桨逆向旋转时载荷波动反相。非定常载荷使旋翼平面法向声压级显著升高(偶极子指向)。

### A2-5 Experimental Study of Quadcopter Acoustics and Performance at Static Thrust Conditions
- **作者/年份/出处**:N. Intaratep, W. N. Alexander, W. J. Devenport, S. M. Grace, A. Dropkin(Virginia Tech),AIAA Aviation,AIAA 2016-2873,2016。
- **链接**:https://www.researchgate.net/publication/303601859
- **核心发现**:四旋翼整机与孤立旋翼的推力/噪声对比。**4 桨工作时,叶频(BPF)、轴频(shaft rate = 1/rev)及其谐波主导整个声谱直至 6000 Hz**;由 2 个非相邻旋翼增至 4 旋翼时宽带噪声显著增加,说明旋翼间尾流相互作用直接放大非定常载荷与宽带成分。谱中同时存在"轴频 + 叶频"两族谱线,是四旋翼谱结构的经典描述。

### 补充:Investigation of Rotor–Airframe Interaction Noise Associated with Small-Scale Rotary-Wing Unmanned Aircraft Systems
- **作者/年份/出处**:N. S. Zawodny, D. D. Boyd,NASA Langley,Journal of the American Helicopter Society 62(3),2017。
- **核心发现**:孤立旋翼-机体构型悬停声学测量:**机臂/机身表面靠近桨盘时,产生可观的 BPF 谐波族音调噪声**(rotor-airframe interaction),量级足以成为小型 UAS 的主导音调源。这说明四旋翼的"机臂正穿过桨盘平面"布局本身就是持续的非定常载荷激励源。

### 对该子问题的初步结论
- **频率特征**:旋翼间干扰载荷具有 **N/rev(N = 叶片数,两叶桨为 2/rev)及其谐波成分(2/rev–6/rev 乃至更高)**,叠加在每个旋翼自身的叶频上;Lee & Lee 2020 明确观测到"blade-wake interaction 的 N-per-rev 周期性"。悬停时四旋翼两桨间的上洗/尾流掺混区使每次桨叶扫过都产生一次载荷深谷,形成强 2/rev 调制。
- **量级特征**:典型商品四旋翼几何(桨尖间距 <0.2D)下,悬停平均推力损失 3–8%,但更重要的是**推力波动可达孤立旋翼的 2–4 倍**(Alvarez & Ning 2020);辐射噪声增加 3–7 dBA;间距 ≥0.75D 时干扰基本消失——这给出了"桨间距"这一设计变量对激励强度的定量敏感度。
- **与直升机对比的关键点**:直升机单主桨的尾流干扰主要是自身桨-涡干扰(BVI,出现在特定下降/前飞状态),悬停时没有持续的相邻旋翼尾流掺混;四旋翼则在**悬停这一主用工况下就持续处于旋翼-旋翼+旋翼-机臂双重干扰场中**,这是四旋翼悬停振动频谱含有丰富 N/rev 成分的根源。

---

## A3 四个转速接近但不完全相同的旋翼叠加产生的拍频(beats)与组合频率激励

### A3-1 Acoustic Effects of Differential Rotor Speeds on Twin-Propeller UAV System
- **作者/年份/出处**:B. B. Turhan, D. Rezgui, M. Azarpeyvand(University of Bristol),Drones 10(4):302,MDPI,2026。
- **DOI**:10.3390/drones10040302
- **核心发现**:对并列双桨(5 叶、9 英寸,6500–9500 rpm)做转速差 ΔN = 0–300 rpm 系统实验(来流 0/14/24 m/s)。**转速差使 BPF 音调分裂为两条谱线,其差值即拍频:Δf = m×BPF_A − m×BPF_B;实测 ΔN=50 rpm → 拍频 4.17 Hz,ΔN=300 rpm → 25 Hz**(5 叶桨,BPF = 5×转频)。时频分析(wavelet)显示周期性幅值调制,并在频谱中出现 Δf 处的低频调制峰。该文从降噪角度利用此效应(异步降低 2–5 dB 音调),**代价是气动性能损失约 5%(ΔN=50 rpm)**。该原理同样适用于振动:两台转速接近的电机的 1P 或 BPF 响应在结构中线性叠加即产生差频拍。

### A3-2 Multirotor Drone Noise at Static Thrust
- **作者/年份/出处**:C. E. Tinney, J. Sirohi(UT Austin),AIAA Journal 56(7):2816–2826,2018。
- **DOI**:10.2514/1.J056827
- **核心发现**:8–12 英寸桨的孤立旋翼、四旋翼、六旋翼静态推力对比(六分力天平 + 环形麦克风阵)。多旋翼谱由**各电机转速对应的叶频谐波族叠加**构成;由于各电机转速由飞控独立调节、彼此略有差异,多旋翼谱中的音调族比孤立旋翼更密,幅值随相干/非相干叠加起伏。该文是多旋翼"多转速源叠加"谱结构的基础文献之一(被引约 270 次)。

### A3-3 Noise attenuation of quadrotor using phase synchronization method
- **作者/年份/出处**:S. Guan, Y. Lu, T. Su, X. Xu,Aerospace Science and Technology 118, 107018,2021。
- **DOI**:10.1016/j.ast.2021.107018
- **核心发现**:从反面验证了多源相位/频率干涉的重要性:对四旋翼实施**转速/相位同步控制**使各桨 BPF 音调相干叠加或分离可控,可显著衰减音调噪声。这证明未同步的自由运行状态下,四旋翼各桨音调与振动的干涉(含拍)状态是随控制输入漂移的——**拍频激励是四旋翼的常态而非特例**。

### 对该子问题的初步结论
- **频率特征**:四旋翼悬停时四台电机名义同速、实际转速差 ΔN 通常在几十 rpm 量级(姿态控制持续输出差动指令),产生**差频(拍频)Δf = k·(f_A − f_B)(k=1 时为 1P 拍,k=叶片数时为 BPF 拍)**,典型量级零点几到几 Hz;以及 f_A + f_j 等和频/组合频率成分。结构响应上表现为低频幅值调制("振动忽大忽小")。
- **量级特征**:目前定量数据主要在声学域(4.17 Hz @ 50 rpm 差、25 Hz @ 300 rpm 差;ΔN=50 rpm 时性能代价约 5%)。**"拍频作为结构振动激励的幅值量化"未找到一手文献直接支撑**——现有文献均在声学/心理声学框架下研究,这是可深入的空白(见文末)。
- **与直升机对比的关键点**:直升机只有单一转速(旋翼/尾桨转速不同但频率相差悬殊、且尾桨远小),不存在量级相近的多源拍;四旋翼四个源频率几乎相等,拍与组合频率是其独有谱现象,且拍频落在飞控姿态环带宽(几 Hz)附近,可能与控制环耦合。

---

## A4 电机电磁转矩纹波(torque ripple)与 ESC 换相产生的高频激励

### A4-1 Cogging Torque Ripple Minimization via Position Based Characterization
- **作者/年份/出处**:M. Piccoli, M. Yim(UPenn ModLab),Robotics: Science and Systems (RSS) X,2014。
- **DOI**:10.15607/RSS.2014.X.042(扩展版:Anticogging: Torque Ripple Suppression, Modeling, and Parameter Selection,https://www.modlabupenn.org/wp-content/uploads/piccoli_matthew_anticogging_torque_ripple_suppression_modeling_and_parameter_selection.pdf)
- **核心发现**:针对低成本外转子无刷电机(多旋翼同款)的**齿槽转矩(cogging torque)**:磁阻效应使电机输出转矩随转子位置周期波动,在位置域表征并前馈补偿后,**11 台电机平均消除 69% 的转矩纹波**。齿槽转矩频率 = 每转磁阻周期数(槽数与极数的最小公倍数相关),直接构成随转速变化的电磁激励阶次。该文动机之一即四旋翼:齿槽纹波引起机身振动与噪声,污染机载传感与控制。

### A4-2 Acoustic Characterization and Prediction of Representative, Small-Scale Rotary-Wing Unmanned Aircraft System Components
- **作者/年份/出处**:N. S. Zawodny, D. D. Boyd, C. L. Burley(NASA Langley),AHS Forum 72,2016。
- **链接**:NASA NTRS(被 Alvarez et al. 2020、Lee & Lee 2020 用作孤立旋翼声学验证基准)
- **核心发现**:对小型旋翼 UAS 代表性组件(孤立旋翼+电机,DJI 9443 与 APC 10x7)在悬停状态做性能与声学测量,**谱中可分辨电机/电气成分与桨叶气动成分**,提供了把电磁激励从气动激励中分离出来的基准数据集。后续研究(如 Alvarez 2020 VFS 演示中专门标注的 motor noise 谱)据此在仿真中剔除电机噪声。

### A4-3 (交叉引用)Moreira et al. 2024,Aerospace 11:274
- **核心发现(A4 相关部分)**:在全部旋转工况的载荷谱中,**始终存在与气动无关的"第 14 阶"(14×转频)激励峰,且与入流角无关**;作者判定其来自试验电机的电磁源——该电机为 **28 极(14 对极),每转 14 个电磁周期**。这给出了电磁激励频率的一般公式:**f_EM = 极对数 × 转速(+6×电角频率的换相纹波谐波)**,对典型 12N14P 多旋翼电机即 7×或 14×转频(视极对数)。
- 六步梯形波换相的 ESC 还在每次换相产生转矩阶跃,纹波频率为 6×电频率 = 6×极对数×转频(例如 7 对极电机即 42×转频;此为 BLDC 驱动理论共识,**专门针对四旋翼实测该 6 阶换相纹波振动幅值的一手文献未找到**,仅有电机驱动领域的一般性研究,如 Li 2022, PMC8877120)。

### 对该子问题的初步结论
- **频率特征**:电磁激励集中在**转频的整数倍高阶次**:齿槽/磁阻纹波 ≈ 每转极对数或槽数-极数组合周期数(典型 7×/14×/12×转频);六步换相纹波 = 6×极对数×转频;PWM 载频(20–48 kHz)通常高于结构关切频带。以 5400 rpm(90 Hz 转频)的 7 对极电机为例:齿槽族约 630/1260 Hz,换相纹波约 3780 Hz——均落在机臂高阶模态与加速度计带内。
- **量级特征**:无补偿低成本电机齿槽转矩纹波可被位置域补偿平均消除 69%(Piccoli & Yim),说明其未补偿时占电机自激励的主要份额;但与桨叶气动激励相比,电机单独(无桨)的振动力水平低(Verbeke 2016:无桨时电机力水平远低于带桨)。**结论:电磁激励是高频段的次要但普遍存在的成分,在整机谱中表现为不随入流/工况变化、只随转速移动的固定阶次线。**
- **与直升机对比的关键点**:直升机涡轴/活塞发动机也有转速谐波激励,但经过主减速器与隔振系统衰减;四旋翼电机直连桨毂与机臂,电磁纹波转矩直接作用于桨-机臂系统,无任何中间衰减环节。

---

## A5 桨叶气动弹性/柔性桨变形、前飞入流不均匀引起的周期性气动力

### A5-1 (主文献)Wind Tunnel Investigation of Transient Propeller Loads for Non-Axial Inflow Conditions
- **作者/年份/出处**:C. Moreira, N. Herzog, C. Breitsamter(TUM),Aerospace 11(4):274,2024。
- **DOI**:10.3390/aerospace11040274
- **核心发现(A5 部分)**:入流角从 0° 扫到 90°(风洞 10/25 m/s,3000–6000 rpm,2–5 叶 457 mm 桨)。**推力与面内力以 BPF 及其谐波振荡;幅值随入流角单调增大、随叶片数减少而增大**。3 叶桨 5000 rpm、入流角 90° 时谱中 3P(BPF)与 6P(2×BPF)显著;**两叶桨在高入流角下 2×BPF(即 4×转频)幅值可与 BPF 相当甚至更高**,且所有转频谐波族被广泛激起。载荷 RMS 在大入流角、少叶片时最大。前飞/斜流状态下载荷波动远大于轴向状态——定量支撑"悬停次要、前飞显著增大"的假设。

### A5-2 Research on the Calculation Method of Propeller 1P Loads Based on the Blade Element Momentum Theory
- **作者/年份/出处**:W. Yan, X. Tian, J. Zhou, K. Zhang,Aerospace 11(5):332,2024。
- **DOI**:10.3390/aerospace11050332
- **核心发现**:BEMT + Pitt–Peters 非均匀入流 + Prandtl 叶尖修正 + 叶根分离修正,建立斜入流下螺旋桨 **1P 载荷**(面内弯曲矩与切向力)快速算法,与 CFD 偏差 <±6%。**单片桨叶的 1P 载荷在方位角 90° 附近最大、270° 附近最小**;入流角 9°→15°→20° 以上时波动幅值持续增大、波形复杂化(超大入流角下因流动分离/滞止而先增后减)。确认:**入流不均匀(斜流)直接产生 1/rev 面内交变力与力矩,作用于桨毂与电机安装结构**。

### A5-3 Design of Flexible Propellers with Optimized Load-Distribution Characteristics
- **作者/年份/出处**:J. Sodja, R. Dražumerič, T. Kosel, P. Marzocca,Journal of Aircraft 51(1),2014。
- **DOI**:10.2514/1.C032131
- **核心发现**:建立柔性(气动弹性剪裁)桨叶的数学模型并实验验证:桨叶在气动载荷下的弹性变形改变局部攻角与载荷分布,可用于离心/气动扭转来改善载荷分布。**柔性桨的本质是"载荷→变形→载荷"的流固耦合**,其动力学含义是:变形使桨叶一阶挥舞/扭转频率可能与气动激励(1P、BPF)相互作用,产生附加周期载荷与谐振风险(该文侧重定常性能优化,柔性变形引起的**动态**载荷波动量化未展开,是后续空白)。

### A5-4 Experimental Analysis of Propeller Forces and Moments at High Angle of Incidence
- **作者/年份/出处**:Y. Leng, T. Jardin, M. Bronz, J.-M. Moschetta(ISAE-SUPAERO),AIAA SciTech 2019 Forum,San Diego,2019。
- **链接**:AIAA 论文库(从 Moreira et al. 2024 参考文献确认)
- **核心发现**:小型螺旋桨在 0°–70°+ 大入流角下的六分力试验:入流角增大时**面内力与俯仰/偏航力矩非线性增长**,并出现迟滞与流动分离导致的非定常载荷,证实前飞/过渡飞行状态下面内交变载荷远超轴向状态——对倾转旋翼与俯仰姿态大的四旋翼前飞工况,这是重要激励源。

### 对该子问题的初步结论
- **频率特征**:前飞/斜入流不均匀产生 **1/rev 面内交变力与力矩**(方位 90°/270° 峰谷)+ **BPF 及其谐波族的推力波动**(2 叶桨高入流角时 2×BPF 可超过 BPF 本身);柔性桨气动力还可能与桨叶固有模态耦合产生更丰富的周期成分。悬停(轴向均匀入流)时该项激励退化为仅由残余入流畸变(地面效应、来流湍流)驱动的小量级成分。
- **量级特征**:载荷 RMS 随入流角增大而增大,2 叶桨比 3–5 叶桨对入流不均更敏感(Moreira 2024);1P 面内载荷最大值出现在方位 90°(Yan 2024)。**柔性桨变形对整机振动量级的直接贡献(动态变形→推力波动的闭环量级)未找到一手文献定量给出**——现有柔性桨文献(Sodja 线)聚焦定常性能。
- **与直升机对比的关键点**:直升机桨叶本身就是带铰链的高柔性系统,挥舞/摆振由铰链与阻尼器有序吸收;四旋翼的塑料/碳纤桨刚性相对大、无铰链,入流不均产生的 1P 力矩直接传给电机安装座与机臂;且四旋翼前飞时桨盘始终处于大入流角斜流状态(机身低头 10–30°),使该项激励成为巡航工况的常态主激励。

---

## 研究空白与可深入的方向

1. **拍频作为"结构振动"激励的定量研究缺失**:A3 文献几乎全部在声学/心理声学框架下研究差速拍(如 Turhan 2026),给出的是 dB 而非结构响应幅值。四旋翼机架上 1P 拍(ΔN 引起的零点几–几 Hz 幅值调制)对 IMU 估计、飞控耦合的影响**未找到一手文献系统量化**——可结合 al-Haddad 2025 数据集(若含时间同步的电机转速信息)或补充实验做:拍频包络谱与 ΔN 的标定关系。这是明确空白。
2. **整机谱的激励源分离/归因方法**:现有文献各自孤立研究单一源(不平衡、干扰、电磁),缺少"同一台四旋翼整机谱中,1P/BPF/电磁阶次/拍频各占多少"的系统性拆解方法。可行路径:多转速阶次跟踪(order tracking)+ 工况对比(拆桨/换桨/换电机/单旋翼 vs 四旋翼),与 A1–A5 各源的特征频率一一对应。
3. **2/rev–6/rev 气动干扰载荷的"结构力"标定**:A2 文献给出的定量多为推力系数波动与噪声 dBA,直接以牛顿计的机架传递力测量较少(Verbeke 2016 只测了单旋翼单元)。四旋翼构型下各机臂安装点的干扰载荷分布(同侧/对角/前后)如何,可做天平台架对比实验。
4. **柔性桨动态气弹耦合对振动的贡献**:Sodja 线研究止于定常优化;柔性桨在 1P/BPF 激励下的动态变形放大(叶片共振、变形-载荷正反馈)缺乏面向"振动"的定量数据,尤其是商品塑料桨(模态频率接近 BPF 的风险)。
5. **ESC 换相纹波对机臂振动的实测贡献**:6×极对数×转频的换相转矩纹波在结构中的表现,多旋翼领域缺少专门实测(电机驱动领域有一般理论),换 ESC(梯形 vs FOC)对比实验是一个低成本高区分度的验证点。
6. **与直升机的正面对比叙事**(衔接 C 域):A 域文献已可拼出机理对比——直升机靠铰链/阻尼器/隔振系统性吸收 1P 与 N/rev,四旋翼则四个源直连机臂且相互干扰、含拍频与电磁阶次;但**"同一振动指标下两类机型的直接对比数据"仍需 C4 子域专门调研**(本域未找到直接对比一手文献)。

---

## 附:本文件收录文献清单(按出现顺序)

| # | 文献(英文原题) | 出处/年份 | 子问题 |
|---|---|---|---|
| 1 | Vibration analysis of a UAV multirotor frame | ISMA2016, 2016 | A1 |
| 2 | Vibration-Based Propeller Fault Diagnosis for Multicopters | ICUAS (IEEE), 2018(+TMech 2020) | A1 |
| 3 | Wind Tunnel Investigation of Transient Propeller Loads for Non-Axial Inflow Conditions | Aerospace 11:274, 2024 | A1/A4/A5 |
| 4 | An Experimental Investigation on Rotor-to-Rotor Interactions of Small UAV Propellers | AIAA 2017-3744, 2017 | A2 |
| 5 | High-fidelity Modeling of Multirotor Aerodynamic Interactions for Aircraft Design | AIAA Journal, 2020 | A2 |
| 6 | Rotor-on-Rotor Aeroacoustic Interactions of Multirotor in Hover | VFS 76th Forum, 2020 | A2 |
| 7 | Rotor interactional effects on aerodynamic and noise characteristics of a small multirotor UAV | Physics of Fluids 32:047107, 2020 | A2 |
| 8 | Experimental Study of Quadcopter Acoustics and Performance at Static Thrust Conditions | AIAA 2016-2873, 2016 | A2/A3 |
| 9 | Investigation of Rotor–Airframe Interaction Noise Associated with Small-Scale Rotary-Wing UAS | J. AHS 62(3), 2017 | A2 |
| 10 | Acoustic Effects of Differential Rotor Speeds on Twin-Propeller UAV System | Drones 10:302, 2026 | A3 |
| 11 | Multirotor Drone Noise at Static Thrust | AIAA Journal 56(7), 2018 | A3 |
| 12 | Noise attenuation of quadrotor using phase synchronization method | AST 118:107018, 2021 | A3 |
| 13 | Cogging Torque Ripple Minimization via Position Based Characterization | RSS X, 2014 | A4 |
| 14 | Acoustic Characterization and Prediction of Representative, Small-Scale Rotary-Wing UAS Components | AHS Forum 72, 2016 | A4 |
| 15 | Research on the Calculation Method of Propeller 1P Loads Based on the BEMT | Aerospace 11:332, 2024 | A5 |
| 16 | Design of Flexible Propellers with Optimized Load-Distribution Characteristics | J. Aircraft 51(1), 2014 | A5 |
| 17 | Experimental Analysis of Propeller Forces and Moments at High Angle of Incidence | AIAA SciTech, 2019 | A5 |

*说明:文中标注"未找到一手文献支撑"的论点包括——不平衡 2/rev 与 1/rev 的幅值比、ESC 六步换相纹波在四旋翼机架振动的实测幅值、拍频的结构振动幅值量化、柔性桨动态变形对振动的直接贡献、四旋翼 vs 直升机振动水平的直接对比。*

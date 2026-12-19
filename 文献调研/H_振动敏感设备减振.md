# H 振动敏感/高精度设备的减振方案调研

> 调研对象:对振动敏感或依赖高精度的设备(激光雷达、相机云台、惯导 IMU、精密光学平台、硬盘),目标是提炼"部件特征 → 同类设备 → 减振方案"类比库中【振动敏感设备】品类的素材。
> 用途:为四旋翼无人机部件减振设计提供跨领域类比(机载 LiDAR、云台、IMU 与无人机平台场景直接同构)。
> 调研日期:2026-12-18。检索工具:WebSearch + webReader。

---

## H1 车载/机载激光雷达(LiDAR)

### 振源与振动环境
- **道路/载体激励**:粗糙路面(砾石路振动主频约 ≤60 Hz,沥青路约 ≤150 Hz)、减速带冲击、破损路面宽带随机激励(Schlager et al., IEEE OJ-ITS 2022)。
- **车载电子/电机部件**:产生更高频率振动(数百 Hz 至 kHz 级)。
- **实测量级参考**:德国德累斯顿最颠簸路面垂向最大幅值约 0.36 g(≈3.5 m/s²);车载激光平台三种路面实测激光头安装点三轴合成 RMS 加速度:平整沥青约 748 mm/s²、连续减速带约 960 mm/s²、破损石块路约 1234 mm/s²(Xiao et al., Machines 2026, 车速约 5 km/h)。
- **标准环境等级**:车载电子件功能安全测试常用 ISO 16750-3 / ISO 12405-2(频率上限约 2 kHz);Ouster OS1-64 出厂按 IEC 60068-2-64 做 10–1000 Hz、最大 3 g RMS 宽带随机振动,冲击按 IEC 60068-2-2 100 g peak;疲劳测试载荷高达 30 m/s²。垂直方向通常是标准中加速度最大的方向。
- **内部振源**:机械式/旋转式 LiDAR 自带旋转机构(约 10 Hz 转速)与 MEMS 微镜(谐振式扫描,数 kHz),既是振源也是敏感件。

### 为什么对振动敏感(失效机理)
- **点云几何退化**:载体角振动(姿态振动)引起的定位误差大于线振动(Ma et al. 2012, 机载 LiDAR 几何分析);振动造成点云位移、错层、鬼影。
- **点丢失(information loss/dropout)**:Schlager et al. 对 Ouster OS1-64 做 6–2000 Hz、9/12 m/s² 垂向正弦扫频:静态参考点云约 115,300 点/帧,振动下降至约 111,000–113,500 点/帧,损失随机分布、与距离/强度/ring 编号无关;6 Hz/12 m/s²(位移最大工况)点丢失最严重。垂向峰峰位移最大约 1.2 cm。
- **扫描机构受扰**:MEMS 微镜在外部振动下运动与控制性能受干扰(Hua et al., Micromachines 2021——建立电磁 MEMS 扭转微镜动力学模型并做抗扰控制);FMCW LiDAR 对振动尤其敏感(调频连续波相位被振动调制,Wang et al. 2021 需做时变振动补偿)。
- **农业车载先例**:SICK LMS291(内部旋转镜)装在拖拉机上,随车速增加障碍物定位误差最高达 27%(Periu et al., Can. Biosyst. Eng. 2013)。
- **共振放大**:OS1-64 外壳在 1425 Hz 有一阶共振,但因外壳刚度足够,该共振对点云无显著负面影响(说明"结构刚性化"本身是一种方案);Cao et al.(Optical Engineering 2020)有限元表明其旋转式 LiDAR 安装结构的共振频率高于车载典型频率,振动引起镜面变形仅约 0.0001°。车载激光平台传递共振峰典型在 25 Hz 与 38.5 Hz 附近(Xiao et al. 2026)。
- **测量噪声发散**:振动下点对参考面距离的标准差整体抬高、帧间波动增大(Moon et al., Electronics:退化以随机散布扩张为主而非系统性偏置)。

### 主流减振/隔振方案
| 方案 | 结构与做法 | 定量效果 |
|---|---|---|
| 整机被动隔振安装(橡胶/弹性体垫) | Periu et al. 2013:按振动频率特性、载荷容量、几何与安装位置选择商用隔振器,把 LiDAR 与拖拉机底盘隔离 | 障碍物检测精度随车速的退化显著改善(原误差最高 27%) |
| 隔振系统设计(机载多普勒测风 LiDAR) | Song et al.(J. Opt. Soc. Korea 2013):为车载/机载多普勒测风 LiDAR 设计并实现整套隔振系统 | 风场测量误差由振动引起的分量被抑制(具体见原文) |
| 结构刚性化(避开共振) | 提高外壳/安装结构一阶共振频率,使其高于车载主振频带;OS1-64 外壳 1425 Hz 共振无碍即此思路 | Cao et al.:镜面变形 ~0.0001°,共振不落入车载频段 |
| 阻尼减振平台/安装布局优化 | 车载激光平台通过 FE 随机振动分析对比安装布局与减振措施(0–80 Hz, 2% 阻尼比假设) | 方法论:传递率/相干性/PSD 相关(≈0.979)评估 |
| 动态/算法补偿(振源侧不减、数据侧补) | IMU 辅助高频轨迹估计(Pöppl, ISPRS 2025)、动态补偿抑制振动干扰(Leng et al. 2025)、FMCW 时变振动补偿 | 点云位移/鬼影缓解;与硬件减振互补 |
| 内置 IMU 振动监测 | OS1-64 内置 InvenSense MPU9250(100 Hz 采样) | 50 Hz 以下振动检测准确可靠;>50 Hz 需外部 IMU |
| 钢丝绳隔振器(wire rope isolator) | 不锈钢钢丝绳环,Trelleborg/Enidine/Mecanocaucho/SOCITEC 等商用,耐恶劣环境、抗冲击,多用于车载/机载光电设备 | 覆盖 10 g–6 t 载荷;宽频衰减+冲击保护(产品级) |

### 初步结论
LiDAR 的核心矛盾是"角振动直接进入点云几何、扫描机构(旋转镜/MEMS 镜)对安装运动敏感",工程上形成三级防线:①安装级被动隔振(按振源频率谱选隔振器,25–40 Hz 平台共振峰须避开);②结构刚性化让一阶共振移出车载频带(OS1-64 1425 Hz 无害、Cao 镜面变形 0.0001°);③数据级 IMU 补偿(内置 IMU ≤50 Hz 有效)。对无人机类比:机载 LiDAR 同样面临旋翼拍频(数十至数百 Hz)激励,应先测载体频谱再选隔振器固有频率,并优先抑制角振动。

---

## H2 相机云台/影像稳定

### 振源与振动环境
- 无人机/车辆平台:电机与螺旋桨旋转不平衡产生的窄带激励(主旋翼频率及其谐波,典型几十至数百 Hz)、机身结构模态。
- 相机内部振源:**快门振动(shutter shock)**——机械快门/反光板开合冲击激励机身-镜头系统谐振;滚动快门(Rolling shutter)与卷帘读出使高频振动表现为果冻效应(Jello)。

### 为什么对振动敏感
- 曝光时间内的像移使 MTF 下降、图像模糊;滚动快门逐行曝光把周期性振动"编码"成几何畸变。
- 云台主动稳定带宽有限(直驱力矩电机+IMU 闭环通常数十 Hz 量级),高频振动超出控制带宽时必须靠被动层先衰减,否则还会激励云台结构共振、触发电机抖动。
- 姿态角振动直接改变视轴指向,长焦下像移被焦距放大。

### 主流减振/隔振方案
| 方案 | 结构与做法 | 定量效果 |
|---|---|---|
| 硅胶/橡胶减振球(damping ball)+ 隔振板 | 云台安装板四角装软质"球茎型"(bulb-type)橡胶减振器,商品级硅胶减振球广泛应用(IKSONIC 等);ArduPilot 官方文档推荐 bulb 减振器+必要时塞聚氨酯耳塞增阻尼 | 隔离电机/桨叶高频窄带激励;ArduPilot 建议把加速度计测得振动控制在 0.1 g 以下以保证飞控姿态估计质量 |
| 被动隔振器设计(mini-UAV EO/IR 云台) | IJAST 2023 研究:针对 mini-UAV EO/IR 光电吊舱设计轻量化被动隔振器+云台结构,控制隔振层固有频率避开旋翼激励 | 光电吊舱视轴稳定精度提升(具体值见原文) |
| 主动稳定(三轴直驱云台)+ 被动层串联 | "被动层滤高频 + 主动层稳低频"的分工:被动减振球衰减 >控制带宽的高频;云台 IMU+力矩电机闭环补偿低频姿态 | 主动稳定对数十 Hz 内姿态扰动有效;两层结合实现全频段视轴稳定 |
| 磁吸/磁流变阻尼安装 | 小型云台用磁吸耦合提供无接触阻尼(消费级与工业云台均有采用),避免橡胶蠕变 | 高频小振幅衰减,免维护 |
| 复合材料减振安装座 | Advanced composite vibration damping mount(2026, OA PDF 可下载):复合材料层合结构耗能,替代纯橡胶 | 橡胶/弹性体安装座仍是无人机最广泛方案(结构简单、成本低),复合材料方案进一步减重并拓宽衰减频带 |
| 快门减振 | 电子快门替代机械快门(消除 shutter shock)、反光板预升/延时曝光、机身内 SR 传感器位移稳定 | 消除快门冲击激励的模糊;属"消除内部振源"路线 |
| 压电/主动阻尼 | 传感器-处理器-作动器闭环主动消振(mass damper) | 对窄带残余振动自适应陷波(综述性来源) |

### 初步结论
相机云台确立了"**主动稳定与被动隔振串联分工**"范式:被动层(硅胶球/隔振板,固有频率通常压到激励频率 1/√2 以下)负责超出控制带宽的高频;主动云台负责低频姿态。对无人机类比:任何"需主动稳定"的部件(云台、LiDAR、天线)都应先做被动隔振层,把进入控制回路的振动降到带宽可处理水平;快门减振提示"内部振源可直接消除"是独立于隔振的第四条路线。

---

## H3 光纤陀螺/MEMS IMU 的隔振安装

### 振源与振动环境
- 航空/导弹:发动机、气动抖振、舵面作动、飞行器弯曲模态(弹体一阶弯曲通常数十 Hz);谐振峰值区激励强。
- 无人机:旋翼拍频窄带+机身模态(数百 Hz 至 1 kHz)。
- IMU 自身敏感机理:加速度计为开环质量-弹簧系统,内部结构谐振通常在数百 Hz–kHz;机械抖动激光陀螺自带数百 Hz dither 振源,须与基座隔离防频锁。

### 为什么对振动敏感
- **振动整流误差(VRE, vibration rectification)**:非对称阻尼/摩擦/非线性使交变振动整流出直流偏置,直接进入导航解算成为系统性漂移(Oxford Academic 2024 专文研究 FOG IMU 的耦合分析与振动整流)。
- 角振动使陀螺输出附加角速率整流项;高 g 谐振可致传感器输出饱和/失真。
- 惯导带宽限制:导航解算带宽有限,高于带宽的振动以噪声与整流偏置形式污染输出。

### 主流减振/隔振方案与"固有频率-带宽"权衡惯例
| 方案 | 结构与做法 | 定量效果 |
|---|---|---|
| 环形(ring)/垫圈(grommet)式减振器 | OSTI 报告(roll-isolated IMU 应用):环形与垫圈式弹性减振器用于惯组安装 | 提供 **>100 Hz 外部振动的快速滚降(rapid roll-off)** |
| 单弹性体一体式隔振器(专利 US20020158390A1) | 惯性传感器组件紧凑隔振系统:单一弹性元件承载,避免多减振器固有频率失配引起的耦合模态 | 消除多减振器频率配对问题,减小组装离散 |
| 无人机 MEMS IMU 隔振板 | Cubepilot 社区实测隔振板固有频率;行业经验:机体结构模态数百 Hz–1 kHz,隔振设计目标 **20–30 Hz** 固有频率、避开姿态控制带宽 | 飞控(如 ArduPilot)要求 IMU 振动 <0.1 g,以保证 EKF 姿态估计不发散 |
| 航空/导弹惯组减振器惯例(行业经验值,需按型号核实) | 减振器固有频率典型取 **数十 Hz(常见 45–100 Hz)**、阻尼比约 0.1–0.3;选取原则:①高于载体刚体姿态运动与控制带宽(避免控制-测量耦合和杆臂效应放大);②低于发动机/气动主振频与弹体弯曲模态,提供 ≥√2 以上频率比的衰减;③避开陀螺 dither 频率与加速度计内部谐振;④用阻尼压制共振峰值,降低 VRE | 共振区放大限制在可接受水平,高频段滚降衰减 |
| 安装方式对比 | Oxford 2024:螺栓刚性安装 vs 蜡粘接等固定方式对 IMU 耦合与振动整流的影响 | 硬件安装方式直接改变 VRE 量级(具体对比见原文) |

### 初步结论
IMU 隔振的本质是**三重频率区博弈**:减振器固有频率必须落在"控制带宽之上、振源主频与结构模态之下"的窗口内(导弹惯组惯用 45–100 Hz;无人机 MEMS 常用 20–30 Hz),并用足够阻尼(0.1–0.3)压共振峰、抑制振动整流。对无人机类比:飞控 IMU 与载荷 IMU 的隔振器选型应先测旋翼激励谱与机身模态,再把隔振频率窗口卡在"姿态控制带宽(约 2–10 Hz)以上、旋翼拍频(50–200 Hz)以下",并警惕过低固有频率带来的杆臂误差与冲击位移。

---

## H4 精密仪器/光学平台

### 振源与振动环境
- 地面微振动(1–100 Hz:人行、交通、机械;建筑楼板 1–20 Hz 分量突出)、声耦合。
- 精密测量(干涉仪、原子力显微镜、光刻对准)对亚纳米–纳米级相对位移敏感。

### 为什么对振动敏感
- 光程长变化直接进入干涉信号:纳米级振动即可淹没信号;低频(0.5–5 Hz)楼板振动最难隔离又最常见。

### 主流减振/隔振方案
| 方案 | 结构与做法 | 定量效果 |
|---|---|---|
| 气浮隔振(air isolator)+ 高刚度台体 | 台腿气室自水平伺服;Kinetic Systems"Optical Tables 101":气浮隔振器固有频率典型 **1–3 Hz**;台体设计要求固有频率 **>90–100 Hz**(亚利桑那大学 optomech 教程:隔离器 ~5 Hz 量级+桌面 >100 Hz 的设计哲学) | 2–4 Hz 以上开始隔离;近共振(1–3 Hz)处有放大 |
| 负刚度隔振器(negative-stiffness,如 Minus K MK52) | 挠性弹簧+负刚度模块抵消正刚度,垂向/水平向固有频率低至 **0.5 Hz**,无需气源 | 调至 0.5 Hz 时:2 Hz 处隔离效率 ≈93%、5 Hz 处 ≈99%、10 Hz 处 ≈99.7%;低频隔离性能比气浮台好 **10–100 倍**(Laser Focus World);垂直/水平两向同时实现 0.5 Hz(气浮台水平向通常难做低) |
| 微型/桌面隔振平台(Minus K 等) | 台式负刚度或小型气浮工作台,承载显微/小型光学系统 | 同上原理,适配纳米级仪器 |
| 高刚度台体+宽频阻尼 | 蜂窝芯光学平台+阻尼处理,把台体模态推高并压峰 | 台体 >90 Hz,与隔离器 1–3 Hz 形成宽隔离带 |

### 初步结论
光学平台领域的核心策略是"**把隔振层固有频率压到极低(0.5–3 Hz),同时把台体刚度做到极高(>90 Hz)**",中间形成宽阔的隔离带;负刚度技术用机械方式突破气浮 1–3 Hz 下限至 0.5 Hz,换取 2–10 Hz 频段 93–99.7% 的隔离效率。对无人机类比:该思路对应"软安装+刚性件本体"——对低频主导的扰动,被动层做软比做硬更有效;但 0.5 Hz 级软安装只适用于静态平台,动载体上需与 H3 的频率窗口法折中。

---

## H5 硬盘/磁盘阵列的车载机载抗振(旋转敏感器件先例)

### 振源与振动环境
- 服务器/阵列内部:相邻硬盘主轴(服务器盘 10,000–15,000 RPM)旋转与寻道产生的**旋转振动(rotational vibration, RV)**在机架内互相传递。
- 车载/机载:路面/机体宽带随机振动+冲击(GHI Systems 专文:车载 HDD 环境与振动测试方法)。

### 为什么对振动敏感
- 磁头须跟踪数百纳米宽的窄轨道;RV 使磁头离道,伺服重定位造成 I/O 延迟。现代动平衡良好的硬盘中**线振动影响小、旋转振动才是主要干扰**(HGST/Western Digital RVS 白皮书)。
- 盘片颤振(disk flutter)直接劣化伺服性能(University of Washington HDD 研究:过量振动致读写错误、伺服刻写良率下降)。
- 多盘阵列中振动逐盘扩散、全阵列性能级联下降。

### 主流减振/抗振方案
| 方案 | 结构与做法 | 定量效果 |
|---|---|---|
| Rotational Vibration Safeguard(RVS 前馈补偿) | HGST 硬盘在盘缘与电路板边缘布置振动传感器,检测到振动前馈给磁头作动器,产生等值反向力,使磁头"骑"在振动上不离道(反馈+前馈复合) | 振动激励下基准性能:高端负载 **15%→近 70%**,商务负载 **30%→近 90%**(Deskstar 7K400 实测);扰动后磁头振荡幅度与恢复时间大幅缩短 |
| 双级伺服(dual-stage actuator)+ 压阻传感器 | 音圈电机(VCM)粗动+微驱动器精动;悬架贴应变片感知振动做补偿(Horowitz, UC Berkeley;Toshiba Review 2014) | 高精度磁头定位,振动下维持跟踪精度(伺服带宽内抑制) |
| 阵列级抗振安装(防共振/antiresonance mount) | 服务器/车载阵列用弹性安装使安装共振避开主轴与寻道激励频带;多盘错峰安装降低相干激励 | 行业惯例:安装共振频率避开 10k–15k RPM 主轴激励及其谐波 |
| 车载 HDD 环境试验筛选 | GHI Systems:按车载环境谱对 HDD 做振动/冲击测试选型 | 验证运转状态下的误码与性能保持(方法论文档) |
| 半固态/固态替代 | 车载机载场景大量改用 SSD 消除机械敏感件 | 彻底规避(方案外的路线) |

### 初步结论
硬盘是"**旋转精度件+自带振源+邻件互扰**"的典型:其解决方案层次为——传感器前馈(RVS:振动下性能 15%→70%)>伺服内补偿(双级作动)>安装级隔振(阵列防共振安装)>换原理(SSD)。对无人机类比:对自带旋转部件的精度器件(云台电机、LiDAR 旋转镜),最有效的是"在器件内部测振动并前馈补偿",安装级隔振只是外围;多台同类设备同机安装时会像 RAID 阵列一样互相耦合,需错开激励频率或统一隔振。

---

## 方案汇总表

| 方案 | 所在子类 | 定量效果 | 适用的"部件特征标签" |
|---|---|---|---|
| 商用弹性体隔振器整机安装(按振源谱选型) | H1 LiDAR | 农业车载定位误差(原最高 27%)显著改善 | 敏感高频、角振动敏感、光学测量件 |
| 结构刚性化(一阶共振移出激励频带) | H1 LiDAR | OS1-64 外壳 1425 Hz 共振无碍;镜面变形 ~0.0001° | 谐振敏感、宽带激励环境、轻载光学件 |
| IMU 辅助动态/算法补偿 | H1 LiDAR | 内置 IMU ≤50 Hz 有效;点云位移/鬼影缓解 | 带宽受限、需数据级容错、姿态耦合 |
| 钢丝绳隔振器(wire rope) | H1/机载光电 | 10 g–6 t 载荷,宽频+冲击防护 | 恶劣冲击环境、车载机载、大载荷 |
| 硅胶减振球+隔振板(被动层) | H2 云台 | 电机高频激励隔离;ArduPilot 标准 <0.1 g | 敏感高频、窄带激励(旋翼/电机谐波)、需主动稳定的载荷 |
| 主动云台+被动隔振串联 | H2 云台 | 被动层滤高频、主动层稳低频(数十 Hz 带宽) | 需主动稳定、视轴精度件、双频段分工 |
| 磁吸/磁阻尼安装 | H2 云台 | 高频小振幅衰减、免维护 | 高频小振幅、免维护需求 |
| 快门减振(电子快门/预升) | H2 影像 | 消除快门冲击激励模糊 | 自带内部振源、曝光敏感 |
| 环形/垫圈式减振器 | H3 IMU | >100 Hz 快速滚降 | 带宽受限、高频振源主导 |
| 惯组减振器频率窗口法(45–100 Hz,阻尼 0.1–0.3) | H3 IMU | 共振峰受控、VRE 抑制、高频衰减 | 带宽受限、振动整流敏感、控制-测量耦合风险 |
| 无人机 MEMS IMU 隔振板(20–30 Hz) | H3 IMU | 振动 <0.1 g 保证 EKF 稳定 | 轻载、窄带旋翼激励、姿态估计依赖 |
| 气浮隔振台(1–3 Hz)+高刚度台体(>90 Hz) | H4 光学平台 | 2–4 Hz 起隔离,近共振略放大 | 静态平台、低频微振动、纳米级敏感 |
| 负刚度隔振器(Minus K,0.5 Hz) | H4 光学平台 | 2 Hz:93%、5 Hz:99%、10 Hz:99.7%;低频优于气浮 10–100 倍 | 极低频敏感、两向同低频需求、无气源 |
| RVS 旋转振动前馈补偿 | H5 硬盘 | 振动下性能 15%→70%(高端)、30%→90%(商务) | 旋转精度件、自带传感器、邻件互扰 |
| 双级伺服+悬架应变片 | H5 硬盘 | 带宽内振动抑制、高精度定位 | 旋转精度件、伺服带宽受限 |
| 阵列防共振安装(共振避开主轴激励) | H5 硬盘 | 安装共振与激励错频 | 多台同构设备、自带旋转振源 |
| SSD/原理替换 | H5 硬盘 | 彻底消除机械敏感性 | 旋转敏感件、可换技术路线 |

---

## 图片素材线索表

| 来源 | 图 | 内容 | 链接 |
|---|---|---|---|
| Xiao et al., Machines 2026, 14(9):1089 | Figure 1 | 车载激光应急平台结构(焊接钢架+激光头) | https://www.mdpi.com/machines/machines-14-01089/article_deploy/html/images/machines-14-01089-g001.png |
| 同上 | Figure 2 | 平台前六阶模态振型(25.06–74.64 Hz) | .../machines-14-01089-g002.png |
| 同上 | Figure 7 | 三种路面输入/实测/FE 响应 PSD 对比 | .../machines-14-01089-g007.png |
| 同上 | Figure 9 | 轮支撑→激光头安装座传递率(含 dB 变异性) | .../machines-14-01089-g009.png |
| Schlager et al., IEEE OJ-ITS 2022 | Fig. 1 | OS1-64 安装于振动台+加速度计位置 | scispace PDF(下表)p.2 |
| 同上 | Fig. 4 | 6 Hz–2 kHz 正弦扫频,1425 Hz 外壳共振 | scispace PDF p.5 |
| 同上 | Fig. 8 | 各工况每帧点云点数箱线图(dropout 证据) | scispace PDF p.6 |
| 同上 | Fig. 12 | 各工况目标区 z 向偏差箱线图 | scispace PDF p.7 |
| HGST/WDC RVS 白皮书 2007 | Figure 3 | 有/无 RVS 磁头扰动后轨迹对比 | https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/white-paper/white-paper-rvs.pdf |
| 同上 | Figure 4.2 | 振动下有/无 RVS 性能柱状图(15%→70%) | 同上 |
| Minus K | MK52 产品图/传递率曲线 | 0.5 Hz 负刚度隔振工作台 | https://www.minusk.com/products/mk52-optical-tables-vibration-isolation.html |
| SPIE Newsroom | 负刚度隔振原理图(柔性件+负刚度模块) | https://spie.org/news/1225-negative-stiffness-vibration-isolation-in-laser-and-optical-systems |
| Kinetic Systems | Optical Tables 101 隔离器/台体频率设计图 | https://kineticsystems.com/optical-tables-101 |
| ArduPilot 文档 | bulb 型云台减振器安装实拍 | https://ardupilot.org/copter/docs/common-vibration-damping.html |
| Toshiba Review 66(11), 2014 | 双级作动器结构图 | https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/storage/technology-center/ToshibaReview_vol66n11.pdf |

## 可下载 OA PDF 直链

1. Schlager et al. 2022(CC BY): https://scispace.com/pdf/automotive-lidar-and-vibration-resonance-inertial-3d8xwa18.pdf
2. Xiao et al., Machines 2026(CC BY): https://www.mdpi.com/2075-1702/14/9/1089/pdf?version=1790062908
3. Hua et al., Micromachines 2021(MEMS 微镜抗振,CC BY): https://www.mdpi.com/2072-666X/12/1/69
4. HGST RVS 白皮书: https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/white-paper/white-paper-rvs.pdf
5. OSTI roll-isolated IMU 报告: https://www.osti.gov/servlets/purl/772048
6. 亚利桑那大学光学隔振教程(Kazmierski): https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/10/KazmierskiTutorial1.pdf
7. Horowitz 双级伺服与振动补偿: https://horowitz.me.berkeley.edu/Publications_files/All_papers_numbered/Horowitz_dual-stage_Sydney_IFAC_Mechatronics_04.pdf
8. 复合材料无人机减振安装座(2026): https://reference-global.com/download/article/10.2478/tar-2026-0017.pdf
9. GHI Systems 车载 HDD 振动测试: http://www.ghisys.com/environmentalandvibrationaltestingofharddisk%20drives.pdf
10. IJAST EO/IR 云台被动隔振设计: https://ijast.org/volume-4-issue-1-article-4-2 (HTML;PDF 在页内)
11. Schlager 数据集(Zenodo): https://doi.org/10.5281/zenodo.5770259

## 主要参考来源(Sources)

- [Schlager et al., "Automotive Lidar and Vibration: Resonance, Inertial Measurement Unit, and Effects on the Point Cloud", IEEE OJ-ITS 2022](https://scispace.com/pdf/automotive-lidar-and-vibration-resonance-inertial-3d8xwa18.pdf)
- [Xiao et al., "Finite Element Random-Vibration Analysis of a Vehicle-Mounted Laser Platform Under Three Road Conditions", Machines 2026](https://www.mdpi.com/2075-1702/14/9/1089)
- [Ma et al., "Analysis of positioning errors caused by platform vibration of airborne LiDAR system", 2012](https://www.researchgate.net/publication/261094106_Analysis_of_positioning_errors_caused_by_platform_vibration_of_airborne_LiDAR_system)
- [Moon et al., "Experimental Analysis of LiDAR Distance Measurement Errors", Electronics](https://www.mdpi.com/2079-9292/15/7/1357)
- [ArduPilot Vibration Damping 文档](https://ardupilot.org/copter/docs/common-vibration-damping.html)
- [IJAST, "Passive Isolator Design and Vibration Damping of EO/IR Gimbal Used in mini-UAV"](https://ijast.org/volume-4-issue-1-article-4-2)
- [Advanced Composite Vibration Damping Mount for UAV](https://reference-global.com/download/article/10.2478/tar-2026-0017.pdf)
- [Silicone Rubber Vibration Dampers in Aircraft and UAVs](https://fecisionsilicone.com/blogs/silicone-vibration-dampers)
- [Coupling analysis and vibration rectification of FOG IMU, Oxford Academic 2024](https://academic.oup.com/jom/article/doi/10.1093/jom/ufae036/7778275)
- [OSTI, Roll-Isolated Inertial Measurement Units](https://www.osti.gov/servlets/purl/772048)
- [US Patent 20020158390A1, Compact vibration isolation system for inertial sensor assembly](https://patents.google.com/patent/US20020158390A1/en)
- [Cubepilot 论坛 IMU Anti-Vibration Mounting](https://discuss.cubepilot.org/t/imu-anti-vibration-mounting/4140)
- [Minus K MK52 Optical Table Vibration Isolation](https://www.minusk.com/products/mk52-optical-tables-vibration-isolation.html)
- [SPIE, Negative-stiffness vibration isolation in laser and optical systems](https://spie.org/news/1225-negative-stiffness-vibration-isolation-in-laser-and-optical-systems)
- [AZoNano, Understanding Why Low-Frequency Negative-Stiffness Isolation](https://www.azonano.com/article.aspx?ArticleID=5180)
- [Kinetic Systems, Optical Tables 101](https://kineticsystems.com/optical-tables-101)
- [Univ. of Arizona Optomech Tutorial (Kazmierski)](https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/10/KazmierskiTutorial1.pdf)
- [HGST/Western Digital, Rotational Vibration Safeguard (RVS) White Paper](https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/white-paper/white-paper-rvs.pdf)
- [Horowitz et al., Dual-stage servo systems and vibration compensation](https://horowitz.me.berkeley.edu/Publications_files/All_papers_numbered/Horowitz_dual-stage_Sydney_IFAC_Mechatronics_04.pdf)
- [Toshiba Review vol.66 no.11, Dual-Stage Actuator for HDD](https://toshiba.semicon-storage.com/content/dam/toshiba-ss-v3/master/en/storage/technology-center/ToshibaReview_vol66n11.pdf)
- [GHI Systems, Environmental and Vibration Testing of HDD for Automotive](http://www.ghisys.com/environmentalandvibrationaltestingofharddisk%20drives.pdf)
- [Trelleborg Wire Rope Isolators](https://www.trelleborg.com/en/anti-vibration-solutions/products-and-solutions/shock-mounts/wire-rope-isolators)

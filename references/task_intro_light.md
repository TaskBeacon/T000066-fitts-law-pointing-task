# 费茨定律指向任务：速度—准确性权衡、运动信息量与输入性能测量

目标指向研究需要在运动速度与终点精度相互制约的条件下，对动作难度和运动系统性能作出可比较的量化。费茨定律指向任务（Fitts’ law pointing task）以目标间距和目标宽度构造难度指数，并检验运动时间是否随难度近似线性增长。该范式把快速瞄准动作压缩为少量可操作参数，因而同时服务于运动控制理论、人机交互输入设备评价和感觉运动功能研究。其核心价值不在于宣称某一固定“运动容量”，而在于用受控的距离—宽度组合观察速度—准确性权衡如何随任务、设备和人群而变化（Fitts, 1954; MacKenzie, 1992）。

## 1. 范式提出与理论背景

Fitts（1954）借用信息论中信道容量的思想，要求参与者在两块等宽目标板之间尽快、尽准地连续往返敲击，并以振幅 \(A\) 和目标宽度 \(W\) 定义动作信息需求。原始形式 \(ID=\log_2(2A/W)\) 与平均运动时间（movement time, MT）形成近似线性关系 \(MT=a+bID\)，斜率 \(b\) 表示每增加一比特难度所需的时间。Fitts 与 Peterson（1964）随后将规律扩展到离散动作，并分离选择反应时间与运动时间，说明距离和终点容差主要改变动作执行阶段，而非同等程度地改变刺激选择阶段。

该规律的理论解释经历了从“固定信息通道”到反馈控制与随机最优控制的转变。多次亚动作或视觉—本体感觉修正可解释高难度动作中较长的减速阶段；随机最优模型则把信号依赖噪声、终点方差和移动时长纳入同一约束（Meyer et al., 1988; Elliott et al., 2001）。因此，\(ID\) 是对任务约束的标度，不是对神经信息流的直接观测。斜率、截距和吞吐量反映被试、效应器、输入映射与实验指令共同形成的系统性能。

面向计算机指向，MacKenzie（1992）推广了 Shannon 形式 \(ID=\log_2(A/W+1)\)。该形式在 \(A/W\) 较小时仍为非负值，随后成为人机交互研究的常用定义。二维目标还引出“有效宽度”问题：沿运动方向的可接受范围才与终点误差相关，简单使用水平宽度会在斜向、矩形或不规则目标中误估难度（MacKenzie & Buxton, 1992）。ISO/TS 9241-411:2012 及相关方法学工作进一步规范了重复指向、错误率、有效振幅、有效宽度和吞吐量报告，使模型从动作预测工具转为输入技术比较协议（ISO, 2012; Soukoreff & MacKenzie, 2004）。

信息论类比同时规定了该模型的解释限度。\(ID\) 相同只意味着 \(A/W\) 比值相同，不意味着两种动作具有相同的视觉偏心度、惯性负荷、关节组合或终点可见性。截距 \(a\) 也不是纯粹反应时间；它由设备延迟、选择动作和对观测范围之外的线性外推共同决定。因而，研究更适合比较预先规定且参数范围重叠的条件，而不宜把某项实验的回归方程直接迁移到不同效应器或显示空间。

## 2. 任务逻辑、流程与核心参数

经典往返任务在每一条件内固定 \(A\) 与 \(W\)，左右目标中心相距 \(A\)，参与者交替选择两目标。一次移动从前一目标的成功选择开始，到下一目标被选择结束；MT 因而不应混入初始定位时间。离散版本则从单独起点移向单一目标，可额外估计反应时间。实验通常正交操控多个 \(A\) 与 \(W\)，随机化或平衡条件顺序，并在每个条件收集足够重复试次。主要因变量包括 MT、遗漏或目标外选择率、终点坐标分布、回归截距与斜率，以及吞吐量（throughput, TP）。

正交操控具有构念识别价值。若每一难度水平只对应唯一的距离—宽度组合，线性趋势无法区分距离增加与宽度缩小的独立作用，也难以发现二者造成的运动学差异。多个 \(A\) 与多个 \(W\) 的全因子设计可检验同一 \(ID\) 下的等价性，并评估方向、手别或设备是否与任务几何交互。条件内连续往返提高单位时间内的有效移动数，却可能形成节律和短期预期；离散随机目标降低这种预测性，但会混入搜索与反应选择。范式选择应由待测构念决定。

名义难度 \(ID\) 只使用实验设定的 \(A\) 与 \(W\)。标准化比较更常由观测终点计算有效宽度 \(W_e=4.133SD_x\)，并结合有效振幅 \(A_e\) 得到 \(ID_e=\log_2(A_e/W_e+1)\)，再以 \(TP=ID_e/MT\) 汇总速度和准确性（Soukoreff & MacKenzie, 2004）。斜率倒数 \(1/b\) 也以 bit/s 表示，但它只利用条件均值的回归关系，不能在不同聚合方法之间无条件互换。速度优先指令可缩短 MT 并提高错误率，准确优先指令则产生相反变化；若不以终点分布校正难度，较快但失误较多的策略可能获得虚高性能估计（MacKenzie & Isokoski, 2008）。

反馈和终止规则决定可观察的控制过程。目标外点击若允许重试，MT 会包含在线修正；首次目标外点击若立即终止，则错误率与 MT 分属不同试次。严格禁止错误会促使参与者降低速度，并可能使传统线性形式失配（Murakami & Yamada, 2021）。目标持续可见支持在线视觉反馈，短时呈现、遮挡或极短移动则提高预编程成分。固定超时还会选择性删失高难度条件的慢反应。因此，研究报告应明确起始位置、点击定义、错误处理、时限、反馈和练习，而不能仅报告 \(A\)、\(W\) 与拟合优度。

## 3. 主要行为与神经科学发现

### 3.1 行为规律与动作组织

跨多种手部指向任务，MT 随 \(ID\) 增长的群体平均规律较为一致，但相同 \(ID\) 不保证相同轨迹。较窄目标通常增加减速时间、修正次数和终点约束，较远目标还会提高峰值速度和运动幅度；二者在 \(ID\) 中等价，却可能通过不同运动学过程实现（Elliott et al., 2001）。二维触控进一步受到手指接触面积、遮挡和绝对定位误差影响。近年综述发现，触屏研究既有良好拟合，也有零效应或需修改模型的结果，异质性主要来自设备、姿势、目标几何与误差定义（Chakraborty & Yadav, 2023）。

轨迹分解通常把动作划分为初始推进与终端修正。低难度动作可由较大比例的预编程推进完成；目标变窄后，速度峰值之后的减速阶段延长，更多时间用于视觉反馈和小幅修正。该两成分描述与费茨关系相容，却不能从总 MT 单独识别。只有同步记录位置、速度、加速度和终点分布，才能检验难度效应主要来自启动、推进还是修正。仅有点击时间的任务仍可可靠描述总体性能，但对控制策略的解释必须保持在行为汇总层面。

法则的边界不是随机例外，而常指向未被 \(A/W\) 表示的约束。预先显示整组目标边界时，最远端目标可因阵列边缘信息而不比次远目标更慢，说明视觉分组和可预测性会改变距离效应（Malone et al., 2023）。增强现实与触屏采用相同二维目标采集任务时，触屏在 MT、准确率与吞吐量上均优于增强现实，表明深度知觉、手部追踪和选择映射属于系统性能的一部分（Weiss et al., 2024）。2026 年对二维环形任务的审查还指出，偶数目标会造成相邻移动距离不一致；如果仍把圆直径当作振幅，吞吐量将产生系统偏差（Roig-Maimó et al., 2026）。这些结果支持将费茨定律视为条件化预测模型，而非跨装置不变的生理常数。

### 3.2 动作准备与感觉运动网络证据

脑电研究为难度加工的时间进程提供了任务特异性证据。Kourtis 等（2012）在动作线索与执行信号之间设置 1 s 准备期，发现计划动作的 \(ID\) 与顶枕区 N2、P3b 振幅呈线性关系，且后续 MT 仍服从费茨定律。这表明目标几何在动作开始前已影响知觉信息与运动程序的联结；头皮电位不能据此精确定位单一皮层来源。

功能磁共振研究较少直接使用标准往返指向。动作观察研究发现，被观察动作的 \(ID\) 增加与初级运动皮层、辅助运动区及基底节活动增强相关，而单独改变 \(A\) 或 \(W\) 未产生同样模式（Eskenazi et al., 2012）。该结果支持观察者对动作难度的运动模拟，但不能替代实际执行任务的神经机制证据。猕猴皮层多电极记录进一步显示，初级运动与躯体感觉皮层活动同时编码目标大小和运动参数，且准备期与执行期的关系不同（Ifft et al., 2011）。综合而言，现有证据支持难度约束在准备与在线控制阶段均有神经表征；研究设计、物种和任务类型的差异尚不足以把回归斜率归因于某一脑区的固定容量。

## 4. 范式发展与主要应用

费茨任务已从机械敲击扩展到鼠标、触控、眼动、辅助输入、脑机接口和沉浸式交互。其方法学优势是用同一组难度条件同时比较速度、准确性与系统吞吐量，而应用结论必须限定于具体输入链路。线性回归假设也需检查；残差异方差、低难度区的曲率和极端条件会使单一直线掩盖结构性偏差，替代模型未因此获得普遍优越性（Lin & Cheng, 2021）。

在界面设计中，法则能够预测增大可选区域或缩短指针行程对平均选择时间的影响，但实验目标宽度不能机械等同于日常界面的视觉尺寸。屏幕边缘具有指针越界限制，触控目标受手指接触分布约束，增强现实目标还涉及深度误差。实验室吞吐量用于设备筛选时，应保持显示、增益、姿势和选择方式一致；用于实际界面时，则需另行验证搜索、决策与指向阶段共同形成的总任务时间。

发展与临床研究利用该范式刻画动作约束下的群体差异。儿童、青少年与成人的初步比较显示，吞吐量随发育阶段提高、错误率降低，提示该任务可量化上肢运动成熟；现有证据仍属于小规模概念验证，不能建立个体诊断阈值（Sanchez et al., 2025）。辅助技术研究则关注精细运动受限人群在不同设备上的可用性。此时，低吞吐量可能来自运动控制、视觉、理解、疲劳或设备增益，必须结合误差分布与重复测量解释，而不宜等同于单一神经功能缺损。

## 5. 测量效度与解释边界

费茨关系的高拟合度主要说明条件均值随 \(ID\) 有序变化，不能保证参数具有良好的个体差异信度。Sharif 等（2020）在有、无精细运动限制的参与者中发现，模型拟合总体较高，但吞吐量重测信度偏低，并建议辅助技术评价采用多次测量。稳定的群体斜率、稳定的个人排序和对外部功能的预测效度是三个不同问题。

构念效度取决于参数是否忠实表征可用准确性。只用名义宽度、忽略目标外点击或在不同错误处理规则间比较 \(1/b\)，会削弱吞吐量的可比性。条件数过少或 \(ID\) 范围过窄会使斜率受单个均值强烈影响；练习、疲劳、左右方向和条件顺序也可能改变估计。超时造成的非随机缺失尤其会低估困难条件的 MT。研究应同时报告原始 MT、错误率、终点分布、有效难度、拟合残差与重复测量，而不以单一 TP 值替代完整的速度—准确性结果。

预测效度还取决于测量目的。评估输入设备时，个体与设备的交互是目标信号；评估运动功能时，同一交互可能成为测量混杂。年龄组或临床组的平均差异可提示感觉运动约束改变，不能据此推断单个参与者的病因或功能等级。纵向研究应控制硬件、增益和练习量，并使用多次基线估计个体内变异，才可能区分真实变化与会话波动。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整行为实验源码 | T000066 | PsychoPy/PsyFlow 本地采集 | [GitHub](https://github.com/TaskBeacon/T000066-fitts-law-pointing-task) |
| 浏览器伴随版本源码 | H000066 | 保留相同 16 条件与往返逻辑的网页实现 | [GitHub](https://github.com/TaskBeacon/H000066-fitts-law-pointing-task) |

两个公开仓库均标记为行为采集和 draft 成熟度。H000066 是浏览器伴随版本；现有公开元数据未提供可核验的直接运行地址，因而不将其表述为独立在线测量入口。

### 6.2 实现流程与关键参数

TaskBeacon 当前版本采用单区组、16 个条件集。各条件在区组内随机排序，条件内连续呈现；不使用自适应控制器。参数如下。

| 参数 | 当前设置 |
|---|---|
| 振幅 \(A\) | 6、10、14、18° |
| 目标宽度 \(W\) | 0.75、1.5、2.25、3°；高度 6° |
| 难度指数 | \(\log_2(A/W+1)\)，范围约 1.585–4.644 bit |
| 重复与总量 | 每条件 1 次归位点击＋8 次计分移动；共 144 次呈现、128 次计划计分移动 |
| 反应规则 | 鼠标选择当前左右目标；每目标最长 3 s |
| 结果 | 命中或超时、MT；条件均值回归斜率及其倒数 TP |

![TaskBeacon 费茨定律指向任务流程](../task_flow.png)

**图 1. TaskBeacon 当前实现的试次与分析流程。** 每个条件由一次不计分的左侧归位点击开始，随后在中心距为 \(A\) 的左右青绿色矩形目标之间交替完成 8 次计分选择；四个 \(A\) 水平与四个 \(W\) 水平构成 16 个条件。中央标记持续呈现，单个目标自出现起最多保留 3 s；点中当前目标记录命中与 MT，未在时限内点中记为超时，界面不提供额外奖惩分数。首个归位点击排除于汇总，完成且非归位的移动进入条件均值。程序以名义 Shannon \(ID\) 回归 MT，并报告斜率（s/bit）及 \(1/b\)（bit/s）；任务不实施在线难度调整。

该实现适合演示名义 \(ID\) 与 MT 的关系，并能保留条件、方向、归位标记、命中状态和单次 MT。其 TP 是条件均值对名义 \(ID\) 的斜率倒数；当前汇总未以终点离散程度计算 \(W_e\)，因此不应与采用 \(ID_e/MT\) 的 ISO 有效吞吐量直接互换。3 s 时限还可能使最高难度条件的慢反应转为超时。分析时宜同时报告各条件完成率与 MT，并将超时视为潜在选择性删失。

## 参考文献

Chakraborty, P., & Yadav, S. (2023). Applicability of Fitts’ law to interaction with touchscreen: Review of experimental results. *Theoretical Issues in Ergonomics Science, 24*(5), 532–546. https://doi.org/10.1080/1463922X.2022.2114034

Elliott, D., Helsen, W. F., & Chua, R. (2001). A century later: Woodworth’s (1899) two-component model of goal-directed aiming. *Psychological Bulletin, 127*(3), 342–357. https://doi.org/10.1037/0033-2909.127.3.342

Eskenazi, T., Rotshtein, P., Grosjean, M., & Knoblich, G. (2012). The neural correlates of Fitts’s law in action observation: An fMRI study. *Social Neuroscience, 7*(1), 30–41. https://doi.org/10.1080/17470919.2011.576871

Fitts, P. M. (1954). The information capacity of the human motor system in controlling the amplitude of movement. *Journal of Experimental Psychology, 47*(6), 381–391. https://doi.org/10.1037/h0055392

Fitts, P. M., & Peterson, J. R. (1964). Information capacity of discrete motor responses. *Journal of Experimental Psychology, 67*(2), 103–112. https://doi.org/10.1037/h0045689

Ifft, P. J., Lebedev, M. A., & Nicolelis, M. A. L. (2011). Cortical correlates of Fitts’ law. *Frontiers in Integrative Neuroscience, 5*, Article 85. https://doi.org/10.3389/fnint.2011.00085

International Organization for Standardization. (2012). *Ergonomics of human-system interaction—Part 411: Evaluation methods for the design of physical input devices* (ISO/TS 9241-411:2012). https://www.iso.org/standard/54106.html

Kourtis, D., Sebanz, N., & Knoblich, G. (2012). EEG correlates of Fitts’s law during preparation for action. *Psychological Research, 76*(4), 514–524. https://doi.org/10.1007/s00426-012-0418-z

Lin, C. J., & Cheng, C.-F. (2021). A new approach to modeling the prediction of movement time. *Mathematics, 9*(14), Article 1585. https://doi.org/10.3390/math9141585

MacKenzie, I. S. (1992). Fitts’ law as a research and design tool in human-computer interaction. *Human–Computer Interaction, 7*(1), 91–139. https://doi.org/10.1207/s15327051hci0701_3

MacKenzie, I. S., & Buxton, W. (1992). Extending Fitts’ law to two-dimensional tasks. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 219–226). Association for Computing Machinery. https://doi.org/10.1145/142750.142794

MacKenzie, I. S., & Isokoski, P. (2008). Fitts’ throughput and the speed-accuracy tradeoff. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 1633–1636). Association for Computing Machinery. https://doi.org/10.1145/1357054.1357308

Malone, Q., McNeil, C. J., Passmore, S. R., Glazebrook, C. M., & Dalton, B. H. (2023). A violation of Fitts’ law occurs when a target range is presented before and during movement. *Experimental Brain Research, 241*(10), 2451–2461. https://doi.org/10.1007/s00221-023-06687-6

Meyer, D. E., Abrams, R. A., Kornblum, S., Wright, C. E., & Smith, J. E. K. (1988). Optimality in human motor performance: Ideal control of rapid aimed movements. *Psychological Review, 95*(3), 340–370. https://doi.org/10.1037/0033-295X.95.3.340

Murakami, H., & Yamada, N. (2021). Fitts’ law when errors are not allowed: Quantification of reciprocating trajectories and estimating information processing. *Acta Psychologica, 220*, Article 103418. https://doi.org/10.1016/j.actpsy.2021.103418

Roig-Maimó, M. F., Mas-Sansó, R., & MacKenzie, I. S. (2026). Design of 2D Fitts’ law experiments: An odd thing about targets. *Applied Ergonomics, 131*, Article 104680. https://doi.org/10.1016/j.apergo.2025.104680

Sanchez, C., Urendes, E., Aceves, A., Martínez-Olagüe, M., & Raya, R. (2025). Fitts’ law-based identification of motor development stages for the upper limb: Proof of concept in three age groups. *PeerJ, 13*, Article e19433. https://doi.org/10.7717/peerj.19433

Sharif, A., Pao, V., Reinecke, K., & Wobbrock, J. O. (2020). The reliability of Fitts’s law as a movement model for people with and without limited fine motor function. In *Proceedings of the 22nd International ACM SIGACCESS Conference on Computers and Accessibility* (Article 16, pp. 1–15). Association for Computing Machinery. https://doi.org/10.1145/3373625.3416999

Soukoreff, R. W., & MacKenzie, I. S. (2004). Towards a standard for pointing device evaluation, perspectives on 27 years of Fitts’ law research in HCI. *International Journal of Human-Computer Studies, 61*(6), 751–789. https://doi.org/10.1016/j.ijhcs.2004.09.001

Weiss, H., Tang, J., Williams, C., & Stirling, L. (2024). Performance on a target acquisition task differs between augmented reality and touch screen displays. *Applied Ergonomics, 116*, Article 104185. https://doi.org/10.1016/j.apergo.2023.104185

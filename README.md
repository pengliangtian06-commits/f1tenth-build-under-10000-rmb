# F1TENTH 自组方案推荐（不含已有的 NVIDIA Jetson Orin Nano，预算 10000 RMB 以下）

可以在 1 万元内组出一台性能完整、能跑 ROS 2、支持 LiDAR 避障/建图/竞速的 F1TENTH。最划算的路线是：

> 二手 Traxxas Slash 4x4 或国产 1/10 四驱短卡底盘 + VESC + RPLIDAR A2M12 + 双电池供电 + 遥控硬件急停。

不建议为了“完全复刻官方 BOM”购买全新 Traxxas、高价 Hokuyo 雷达；这两项很容易单独吃掉大半预算。

以下价格按 2026 年 7 月国内常见零售/二手区间估算，不包括你已有的 Jetson Orin Nano。

## 一、首选方案：约 8400～9200 元

假设你已有的是完整 Orin Nano 开发套件，带原厂载板和散热器。

| 部分 | 推荐配置 | 目标价 |
|---|---|---:|
| 底盘 | 二手 Traxxas Slash 4x4 VXL RTR，含电机、舵机、轮胎 | ¥2800 |
| 电机控制器 | Flipsky FSESC 6.7 100A，带 USB | ¥850 |
| 舵机供电 | 独立 6V 5A BEC | ¥100 |
| 主雷达 | SLAMTEC RPLIDAR A2M12 | ¥1700 |
| 行驶电池 | 2S 5200mAh 50C，2 块 | ¥500 |
| Orin 电池 | 4S 4000～5000mAh，1 块 | ¥350 |
| 平衡充电器 | 正品 2～6S 平衡充电器、适配器、防爆袋 | ¥450 |
| 遥控系统 | FlySky FS-i6X + iA6B | ¥350 |
| 安全系统 | 急停、保险丝、XT90、遥控失效保护、模式切换 | ¥250 |
| 上层安装板 | 3mm G10/FR4 板、铜柱、减震件 | ¥300 |
| 无线网络 | Intel AX210 + 双天线 | ¥150 |
| USB 扩展 | 独立供电 USB 3.0 Hub | ¥200 |
| 线材杂项 | 转接线、保险、接插件、风扇、扎带、备用轴承等 | ¥400 |
| 基础合计 | 不含相机和外置 IMU | **约 ¥8400** |
| 可选相机 | IMX296 全局快门 USB 相机 | +¥450 |
| 可选 IMU | BNO085 USB/UART 模块 | +¥250 |
| 完整合计 | 雷达＋相机＋IMU | **约 ¥9100** |

这样还能保留约 900 元用于运费、加工误差、换插头和维修备件。

如果二手 Slash 找不到合适的，换成 1800～2500 元的国产四驱短卡 RTR，总价还能进一步降低，但上层板、转向几何和软件参数需要自己适配。

---

## 二、底盘选配

F1TENTH 不适合普通麦克纳姆机器人底盘。应该选择：

- 1/10 比例；
- 四轮驱动；
- 前轮 Ackermann 转向；
- 独立悬挂；
- 轴距约 320～340mm；
- 轮距约 290～310mm；
- 能承受约 2～3kg 的计算机、雷达和安装板载荷。

### 选项 A：二手 Traxxas Slash 4x4，最推荐

价格：约 ¥2500～3500。

优点：

- 官方 F1TENTH 历史方案采用的就是 Slash 4x4 平台；
- 网上已有大量上层板、雷达支架和参数；
- 备件丰富，差速器和传动可靠；
- 软件中的转向、轴距参数较容易参考现成配置。

购买时检查：

- 前后差速器是否有打齿声；
- 传动轴是否弯曲；
- 舵机是否明显虚位；
- 底盘是否严重变形；
- 最好购买含原装 Velineon 3500KV 电机的版本；
- 原厂 ESC 不作为自动驾驶主控制器，可以留作备用。

### 选项 B：国产 1/10 四驱短卡 RTR，性价比最高

价格：约 ¥1500～2500。

搜索关键词：

- `1/10 四驱 短卡 无刷 RTR`
- `1/10 4WD short course truck`
- `1/10 四驱短卡 滚动底盘`

优点是便宜、配件容易买。缺点是没有标准 F1TENTH 上层板，需要按实车孔位重新画板。

不要购买：

- 1/14 或 1/16 短卡；
- 两驱后驱底盘；
- 塑料主传动齿轮、无法单独买差速器的杂牌车；
- 舵机固定在车桥上的攀爬车底盘；
- 轴距低于 300mm 的底盘。

### 选项 C：ARRMA Senton 4x4 3S BLX

价格：约 ¥3000～4500。

非常结实，适合户外实验，但：

- 比 Slash 重；
- 上层板基本要重新设计；
- 原装 3S 动力过强，自动驾驶初期建议改用 2S；
- 需要重新标定轴距、轮距、转向极限。

### 选项 D：Team Associated Pro4 SC10

价格：约 ¥2500～3500。

转向和悬挂表现较好，适合竞速，但国内备件供应通常不如 Traxxas。

### 选项 E：全新 Traxxas Slash 4x4

价格可能达到 ¥4000～5500。

兼容性最好，但会挤压雷达和安全系统预算。除非明确参加要求接近官方 BOM 的比赛，否则不如购买成色好的二手车。

---

## 三、VESC 电调选配

F1TENTH 的关键不是“能让电机转”，而是需要稳定的低速控制、转速反馈、电流限制和 USB/CAN 通信。因此应使用 VESC，不建议直接使用普通航模 ESC。

### 首选：Flipsky FSESC 6.7 100A

价格：约 ¥800～1200。

推荐理由：

- 电流余量大；
- 相比廉价 VESC 4.12，对 1/10 短卡的启动电流更有容忍度；
- 支持 USB、CAN、转速和电流反馈；
- 可用于有感或无感无刷电机。

### 预算选项：Flipsky Mini FSESC 4.20 50A

价格：约 ¥450～700。

适用于：

- 2S 电池；
- 3200～3500KV 电机；
- 软件电机电流限制在约 25～35A；
- 初期速度不超过约 3～4m/s。

不建议用它驱动高 KV 电机加 3S 电池高速起步。

### 高端选项：原版 Trampa VESC 6

价格通常超过 ¥1600。

质量和固件支持较好，但在本预算内性价比不高。

### 重要注意事项

- 舵机不要直接依赖廉价 VESC 板载 5V 输出。
- 单独使用 6V 5A 或更高规格 BEC 给舵机供电。
- BEC、VESC、舵机控制信号需要共地。
- 第一次配置电机检测时，把车架空，四个轮子离地。
- 先把电机最大电流限制在 20～25A，再逐步增加。
- 启用温度、电流和低电压保护。
- 购买前确认板上确实有 USB 接口和舵机/PPM相关接口，不要只看“VESC兼容”字样。

VESC 的软件和硬件资料可参考 [VESC Project](https://vesc-project.com/)。

---

## 四、电机选配

如果购买 RTR 底盘，优先继续使用原车无刷电机，不必立即更换。

### 首选规格

- 3652 或 3660；
- 3200～3800KV；
- 2S LiPo；
- 有感电机优先，但无感也可以；
- 5mm 电机轴；
- 齿比先用较小电机齿，降低最高车速。

### 选项

| 电机 | 价格 | 适用场景 |
|---|---:|---|
| Traxxas Velineon 3500 | ¥500～800 | Slash 原装、匹配简单 |
| Hobbywing EZRUN 3660 3200KV | ¥350～600 | 稳定、温度和一致性较好 |
| Rocket/Surpass 3660 3300KV 有感 | ¥250～450 | 性价比高 |
| 3652 3300KV | ¥200～400 | 车重较轻、室内低速 |

不建议使用：

- 2S 下超过 4500KV 的电机；
- 3S + 4000KV；
- 没有品牌和温度规格的超低价无刷电机。

F1TENTH 初期不是动力不足，而是制动距离、轮胎抓地和控制周期不够。建议先将软件最高速度限制在 1.5m/s。

---

## 五、转向舵机选配

目标规格：

- 标准尺寸；
- 金属齿；
- 扭矩至少 15kg·cm，推荐 20～30kg·cm；
- 6V 下速度优于 0.15s/60°；
- 最好支持 50～333Hz PWM；
- 转向虚位越小越好。

### 推荐型号层级

| 选项 | 价格 | 特点 |
|---|---:|---|
| DS3235 Pro / 同级 25～35kg 金属齿 | ¥150～250 | 低成本验证用 |
| Power HD 23kg/25kg 系列 | ¥250～400 | 品控和回中较好 |
| JX CLS/HV 系列 | ¥200～350 | 国内容易购买 |
| Savox SC-1258TG/1256TG | ¥550～850 | 竞速、回中和耐久更好 |

如果原车舵机没有明显抖动或虚位，可以先用原车舵机，把预算放到雷达上。

---

## 六、二维雷达选配

### 首选：RPLIDAR A2M12

价格：约 ¥1600～2200。

官方页面列出的 A2M12 规格包括：

- 360° 扫描；
- 约 12m 测距；
- 最高 16k 采样；
- 典型 10Hz 转速，可在约 5～15Hz范围调整；
- 约 0.225°角分辨率。

在 1 万元预算内，它是速度、点数、ROS 支持和可购性相对均衡的方案。规格可参考 [SLAMTEC RPLIDAR A2](https://www.slamtec.com/en/Lidar/A2)。

### 预算方案：YDLIDAR G4

价格：约 ¥800～1300。

优点：

- ROS/ROS 2 驱动较成熟；
- 室内建图、避障够用；
- 成本明显低于 A2。

缺点：

- 高速转弯和强光环境下的表现通常不如更高档雷达；
- 不同批次及型号后缀的参数可能不同，购买前确认接口与 ROS 2 驱动。

### 入门方案：RPLIDAR A1M8

价格：约 ¥900～1300。

适合教学、低速避障和 SLAM。高速竞速时刷新率和远距离点质量不如 A2。

### 极限预算：LDROBOT LD06

价格：约 ¥350～650。

适合低速原型车，但常见的是 UART 接口，需要 USB 转串口和稳固供电。高速动态避障不建议把它作为最终竞赛雷达。

### 性能方案：二手 Hokuyo UST-10LX

价格：约 ¥3500～6000。

优点：

- 以太网通信；
- 抗干扰和测距稳定性较好；
- 更接近高性能 F1TENTH 配置。

但它会明显挤压预算。如果能以 3500 元左右找到状态可靠的二手件，可以取消相机和外置 IMU，把总价控制在万元附近。

### 不建议

- 为高速赛车购买最低价三角测距雷达后直接跑满速；
- 没有 ROS 2 驱动或时间戳不稳定的未知品牌雷达；
- 把消费级深度相机完全替代二维雷达；
- 默认认为便宜雷达能够在室外阳光下保持标称距离。

---

## 七、相机选配

传统 F1TENTH 激光雷达竞速并不强制需要相机。预算不足时，相机可以第二阶段再加。

### 首选：IMX296 全局快门 USB 相机

价格：约 ¥400～800。

建议配置：

- 720p 或 1080p；
- 60fps 左右；
- 120°左右广角无畸变镜头；
- UVC 或明确支持 Jetson/Ubuntu 的驱动。

全局快门比普通滚动快门更适合车辆快速转弯。

### 便宜方案：IMX219 广角 CSI 相机

价格：约 ¥100～250。

适合车道线和低速视觉实验，但滚动快门明显，并且 CSI 排线抗振和驱动适配不如 USB 方便。

### 即插即用：Logitech C920/C922

价格：约 ¥350～600。

UVC 兼容简单，但体积较大、滚动快门，不是最佳竞速相机。

### AI/双目选项：OAK-D Lite

价格：约 ¥1600～2300。

适合目标检测、双目深度和视觉里程计。如果选它，可取消普通相机和外置 IMU，但整车预算会接近上限。

### 深度研究：RealSense D435i

价格：约 ¥2200～3200。

室内 SLAM 和近距离深度实验方便，但户外强光、振动及高速运动时需要谨慎。不是万元内纯竞速方案的优先项。

---

## 八、IMU与里程计选配

LiDAR 避障可以先不装独立 IMU，但做定位、融合和激烈转向时值得添加。

### 首选：BNO085

价格：约 ¥250～500。

优点是内部提供姿态融合，接入较快。建议选择带 USB 或可靠 UART 转接的成品板。

注意：车上的电机、磁铁和大电流线会干扰磁力计。实际使用中可以只融合陀螺仪和加速度计，不强依赖磁航向。

### 选项：ICM-42688-P

价格：约 ¥100～250。

动态性能较好，适合自己做 ROS 2 时间戳和滤波，但开发工作量比 BNO085 大。

### 选项：维特智能 JY901/HWT905 系列

价格：约 ¥250～900。

串口接入方便，适合快速工程集成；购买时选择输出频率足够高、有 ROS 驱动资料的版本。

### 轮速信息

VESC 能提供电机 ERPM，但它不等同于准确轮速：

- 差速器打滑；
- 轮胎空转；
- 电机到车轮存在传动比；
- 轮胎实际半径会变化。

初期可以使用 VESC ERPM 做粗略里程计；要求更高时再在传动轴或车轮上加编码器。

---

## 九、遥控与急停选配

### 遥控器

| 选项 | 价格 | 推荐程度 |
|---|---:|---|
| FlySky FS-i6X + iA6B | ¥350～500 | 性价比首选 |
| RadioLink RC6GS V3 + R7FG | ¥450～650 | 遥控车操作手感更好 |
| DumboRC X6 | ¥180～300 | 最低预算，但必须测试失联保护 |

至少需要：

- 油门；
- 转向；
- 手动/自动模式切换；
- 急停；
- 最好再留一个速度档位通道。

### 建议的三层安全设计

1. 遥控器失联时，接收机必须输出制动/零油门。
2. 独立单片机或 PWM 选择器在手动与自动命令间切换，不能只靠 ROS 软件节点。
3. 车上安装可直接断开动力电池的物理急停或可拔式 XT90 回路。

遥控急停可以先切断 VESC 的使能/控制信号，但车上仍应有物理断电手段。高电流动力线不要串接普通小型继电器。

---

## 十、供电方案

建议把行驶系统和计算系统分开供电，避免加速电流导致 Orin 重启。

```text
2S 动力电池
 ├─ 保险丝 ─ VESC ─ 无刷电机
 └─ 6V 5A BEC ─ 转向舵机

4S 计算电池
 ├─ 保险丝 ─ Orin Nano DC 输入
 └─ 5V 稳压模块 ─ 有源 USB Hub ─ LiDAR / 相机 / IMU

Orin USB ─ VESC USB
```

### 行驶电池

推荐：

- 2S；
- 5000～6000mAh；
- 50C 左右；
- 硬壳电池优先；
- 至少买两块方便轮换。

品牌选项：

- 格氏 Gens Ace：质量较稳；
- CNHL：性价比较好；
- Ovonic：预算方案；
- 原厂 Traxxas：方便但价格较高、接头体系特殊。

### Orin 电池

如果是 NVIDIA 原厂开发套件载板，可考虑使用 4S LiPo 通过保险和正确规格的 DC 插头供电，因为 4S 电压范围约为 12～16.8V；但下单和接线前必须确认你的具体载板输入范围、插头极性及允许电压。

如果是第三方载板：

- 有的只接受固定 12V；
- 有的接受 9～20V；
- 不能根据“Orin Nano”名称直接判断。

固定 12V 载板应使用足够功率的稳压或升降压模块，建议连续输出能力至少 80W，留足 LiDAR、SSD 和 USB 外设余量。

### 充电器

选项：

- SkyRC B6AC 正品；
- ToolkitRC M6D/M7 配合合格电源；
- HOTA D6 Pro，预算充足时使用。

不要购买无法验证真伪、没有可靠平衡充功能的超低价“B6”。

---

## 十一、上层板和结构件

### 首选：3mm G10/FR4

价格约 ¥200～400。

优点：

- 强度高；
- 不导电风险低于碳纤维；
- 比亚克力抗冲击；
- 加工价格适中。

### 选项：2.5～3mm 碳纤维板

价格约 ¥400～800。

轻且刚性好，但导电。Orin、VESC和电源板下面必须加绝缘柱和绝缘垫，切削粉尘也要注意。

### 预算选项：2～3mm 铝板

价格约 ¥200～500。

结实、易加工，但重量较大，并且同样需要绝缘。

不建议亚克力作为最终上层板：碰撞后容易从安装孔附近开裂。

安装布局建议：

- LiDAR 放在顶部中央，尽量高于其他元件；
- Orin 放在中间偏后，减少前轴负载；
- 电池尽量低且靠近底盘中心；
- VESC远离 LiDAR 和 IMU；
- IMU靠近车辆质心；
- 大电流线与 USB、IMU 线分开走；
- 使用锁紧螺母、螺纹胶和减震垫。

---

## 十二、网络、存储与接口配件

### Wi-Fi

Orin Nano 开发板如果没有无线网卡，推荐：

- Intel AX210 M.2 Key-E；
- 配套两根天线和转接线；
- 约 ¥150～250。

不要买 AX211，它依赖 Intel CNVio，通常不适合 Jetson。

### USB Hub

建议使用独立供电的 USB 3.0 Hub，连接：

- LiDAR；
- VESC；
- 相机；
- IMU。

不要把所有传感器都挂在无供电小 Hub 上，否则容易随机掉设备。

### SSD

如果你尚未安装 NVMe SSD，建议增加：

- 500GB TLC NVMe：约 ¥250～400；
- 1TB TLC NVMe：约 ¥400～600。

录制 LiDAR、相机和 ROS bag 时，500GB 比 microSD 实用得多。若需要另买 SSD，可以先取消外置 IMU或普通相机以保持预算。

---

## 十三、三个预算档位

### 经济教学版：约 ¥6200～7500

- 国产四驱短卡 RTR；
- Mini FSESC 4.20；
- YDLIDAR G4 或 RPLIDAR A1；
- 2S 双电池；
- FlySky 遥控；
- G10 上层板；
- 无相机；
- 无外置 IMU。

适合低速避障、建图、纯追踪、壁随动和基础竞速。

### 均衡推荐版：约 ¥8400～9200

- 二手 Traxxas Slash 4x4；
- FSESC 6.7；
- RPLIDAR A2M12；
- 双电池隔离；
- 遥控急停；
- AX210；
- 有源 USB Hub；
- 可选 IMX296 相机和 BNO085。

这是最推荐的组合。

### 雷达优先版：约 ¥9000～10000

- 国产四驱短卡或低价二手 Slash；
- FSESC 6.7；
- 二手 Hokuyo UST-10LX；
- 不装相机；
- 暂不装外置 IMU；
- 其他安全和供电配置不缩水。

适合更重视高速定位与雷达稳定性的场景。

---

## 十四、采购优先顺序

建议按以下顺序购买，避免买到互不兼容的部件：

1. 确定底盘，测量轴距、轮距、上层安装孔和剩余载荷。
2. 确认 Orin 是原厂载板还是第三方载板，核对供电规格。
3. 购买 VESC、BEC、遥控器和安全件，先完成可靠遥控驾驶。
4. 购买 LiDAR，完成低速避障和建图。
5. 加工 G10 上层板并整理供电、USB 和散热。
6. 最后根据算法方向决定是否买相机、IMU或更高档雷达。

车辆第一次下地时，建议软件限速 1～1.5m/s，确认急停、遥控失联保护、制动和转向方向全部正常后再逐步提速。

官方历史 BOM 可参考 [F1TENTH Bill of Materials](https://f1tenth.readthedocs.io/en/ros1/getting_started/build_car/bom.html)。该页面采用 Traxxas Slash 4x4 平台，但页面最后更新时间较早；如果准备参加正式赛事，需再按对应赛事当年的规则确认底盘、尺寸、急停和传感器限制。

---

## 十五、组装成功后的功能及用途

组装成功后，它本质上是一台搭载 Jetson Orin Nano 的 1/10 比例自动驾驶赛车平台：能自己感知环境、规划路径、控制转向和速度，并在赛道或室内环境中自主行驶。

最直接能做的功能有：

- 自动避障  
  LiDAR 持续扫描前方和四周，车辆检测到墙、路障、锥桶或其他车辆后减速、绕行或停车。

- 自主循迹与竞速  
  在已知赛道地图上，车辆能计算最快或较安全的行驶路线，自动控制转向、加速和刹车，完成 F1TENTH 风格的圈速竞速。

- 建图与定位（SLAM）  
  第一次进入陌生场地时，用 LiDAR 建二维地图；之后可在地图中实时定位自己所在位置。适用于走廊、实验室、停车场或小型赛道。

- 路径规划  
  你在地图上设一个目标点，车可以规划一条不撞障碍物的路径开过去。常用算法包括 A*、Dijkstra、RRT、Pure Pursuit、MPC 等。

- 视觉识别（加装相机后）  
  可以做车道线识别、交通锥识别、标志检测、目标跟踪、红绿灯实验，或用视觉辅助避障。

- 多传感器融合  
  融合 LiDAR、IMU、车轮/电机转速和相机数据，提高定位稳定性；这是真实自动驾驶系统的核心能力之一。

- 遥控与自动驾驶切换  
  平时可当普通遥控短卡驾驶；需要时切到自动模式。遥控急停和物理断电用于安全保护。

- ROS 2 学习与开发平台  
  可以实际运行 ROS 2 节点、话题、TF 坐标系、导航栈、录制 rosbag、做仿真到实车迁移。这比只在电脑模拟器里学习更接近真实机器人开发。

它特别适合下面几类用途：

| 用途 | 可以做什么 |
|---|---|
| 自动驾驶算法学习 | 路径规划、轨迹跟踪、局部避障、MPC、强化学习 |
| ROS 2 实战 | 传感器驱动、坐标变换、建图、定位、导航 |
| 课程/比赛 | F1TENTH 竞速、机器人课程设计、毕业设计 |
| 科研原型验证 | 测试新的控制、感知、融合或规划算法 |
| 作品集项目 | 展示从硬件、电气、嵌入式到 AI/ROS 的完整能力 |
| 小型配送/巡检验证 | 在封闭环境做导航与障碍物绕行原型 |

推荐按难度分四步实现：

1. 手动遥控稳定行驶  
   先调好 VESC、转向、急停、失联保护和电池供电。

2. 传感器可视化  
   在 Orin 上看到 LiDAR 点云/激光扫描数据，确认坐标方向和 USB 稳定性。

3. 自动基础功能  
   先做“前方障碍停车”“壁随动”“跟随走廊”“锥桶避障”。

4. 完整自主竞速  
   建图、定位、全局路径、局部轨迹规划、速度规划和闭环控制。

最终效果可以理解成：你在地图上指定赛道或目标点后，车辆会用雷达理解周围环境，实时算出该往哪里转、开多快，在不撞障碍物的前提下自主行驶；加相机后，还能进一步理解车道线、锥桶或目标物。

---

## 十六、F1TENTH 开源代码与软件方案推荐

已有一套很成熟的组合可以直接作为主线。对于 **Orin Nano + VESC + RPLIDAR + 1/10 四驱底盘**，最推荐：

> **官方 `f1tenth_system` 负责实车驱动与安全底座 + 滑铁卢大学 `f1tenth_ws` 负责建图、定位、循迹与避障 + 官方 Gym 在仿真中验证。**

它不是一个“一键安装就可直接跑”的单仓库，但这是最接近高校真实 F1TENTH 实车开发的方法。

### 最值得用的开源项目

| 项目 | 来源 / 热度 | 做什么 | 是否适合实车 |
|---|---:|---|---|
| [f1tenth/f1tenth_system](https://github.com/f1tenth/f1tenth_system) | F1TENTH 官方，约 122★ | 实车底层驱动、VESC、遥控、安全切换、Ackermann 控制接口 | **必须优先看** |
| [f1tenth/vesc](https://github.com/f1tenth/vesc) | F1TENTH 官方，约 79★ | ROS 1 / ROS 2 的 VESC 控制、转向和轮速/里程计接口 | **必须用或重点参考** |
| [CL2-UWaterloo/f1tenth_ws](https://github.com/CL2-UWaterloo/f1tenth_ws) | 滑铁卢大学 CL2 实验室，约 505★ | ROS 2 实车完整赛车栈：SLAM、粒子滤波定位、Pure Pursuit、Stanley 避障、赛道线 | **最推荐的高校方案** |
| [f1tenth/f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros) | F1TENTH 官方，约 281★ | ROS 2 与 F1TENTH Gym 的桥接仿真 | **先仿真后上车** |
| [f1tenth/f1tenth_gym](https://github.com/f1tenth/f1tenth_gym) | F1TENTH 官方，约 246★ | Python F1TENTH 赛车仿真环境 | 算法测试、强化学习 |
| [f1tenth/f1tenth_labs_openrepo](https://github.com/f1tenth/f1tenth_labs_openrepo) | F1TENTH 官方课程，约 75★ | 课程实验：ROS 2、墙壁跟随、Follow-the-Gap、规划、MPC、视觉 | **最适合从零学习** |
| [f1tenth/f1tenth_planning](https://github.com/f1tenth/f1tenth_planning) | F1TENTH 官方，约 45★ | 多种运动规划器的集中实现 | 用于补充/比较算法 |
| [BDEvan5/f1tenth_benchmarks](https://github.com/BDEvan5/f1tenth_benchmarks) | 社区研究项目，约 49★ | 常见自动赛车算法与性能基准 | 写论文、做算法对比很有用 |
| [linklab-uva/f1tenth-course-labs](https://github.com/linklab-uva/f1tenth-course-labs) | 弗吉尼亚大学课程 | 完整课程练习与实践代码 | 适合系统补基础 |
| [Slamtec/sllidar_ros2](https://github.com/Slamtec/sllidar_ros2) | 思岚官方，约 215★ | RPLIDAR A 系列 ROS 2 驱动 | **A2/A1 雷达应使用** |
| [SteveMacenski/slam_toolbox](https://github.com/SteveMacenski/slam_toolbox) | ROS 2 主流项目，约 2.5k★ | 2D LiDAR 建图和定位 | **推荐用于建图** |
| [ros-navigation/navigation2](https://github.com/ros-navigation/navigation2) | ROS 2 官方导航框架，约 4.5k★ | 通用导航、路径规划、避障 | 适合“导航车”，竞速本身不优先 |

### 实际软件架构

```text
遥控器 ───────┐
              ├─ 安全/模式仲裁 ── /drive ── Ackermann-to-VESC ── VESC ── 电机、舵机
自动驾驶节点 ─┘

RPLIDAR A2 ── sllidar_ros2 ── /scan
VESC ─────────────────────── /odom、速度/电机状态
IMU（可选）────────────────── /imu

/scan + /odom + /imu
        ↓
slam_toolbox：建图
        ↓
Particle Filter / AMCL：地图定位
        ↓
Pure Pursuit / Stanley / Follow-the-Gap / MPC
        ↓
/drive
```

其中最重要的接口是：

- 输入给车辆：`/drive`，类型为 `ackermann_msgs/AckermannDriveStamped`
- 雷达数据：`/scan`，类型为 `sensor_msgs/LaserScan`
- 里程计：`/odom`
- IMU：`/imu` 或类似话题
- 车辆底层必须提供：VESC 电机控制、转向 PWM、限速、失联保护、手动/自动模式切换

官方 `f1tenth_system` 的 README 明确使用 `/drive`、`/scan`、`/odom` 等接口；这也是选择其他算法项目时最值得坚持的统一标准。

### 最推荐的落地组合

#### 第一阶段：先让实车可靠地跑

采用：

- [f1tenth_system](https://github.com/f1tenth/f1tenth_system)
- [f1tenth/vesc](https://github.com/f1tenth/vesc)
- [Slamtec/sllidar_ros2](https://github.com/Slamtec/sllidar_ros2)

目标：

- 手柄遥控；
- VESC 驱动电机与转向；
- 雷达稳定发布 `/scan`；
- VESC 发布 `/odom`；
- 手动 / 自动模式切换；
- 急停、失联保护和限速可靠。

注意：官方 `f1tenth_system` 参考配置常搭配 Hokuyo 雷达。使用 RPLIDAR 时，不是整个系统不能用，而是把其中的 Hokuyo `urg_node` 换成 `sllidar_ros2`，并保证同样发布到 `/scan` 即可。

#### 第二阶段：低风险自动驾驶

从官方课程做起：

- Wall Follow：沿墙行驶；
- Follow-the-Gap：根据 LiDAR 空隙避障；
- Safety Node：前方距离过近时强制限速或停车；
- Pure Pursuit：跟随预定义路径点。

优先学习资源：

- [F1TENTH Labs](https://github.com/f1tenth/f1tenth_labs_openrepo)
- [F1TENTH Planning](https://github.com/f1tenth/f1tenth_planning)

这一阶段做完，车辆就已经能参加校内展示、机器人创意赛项目预答辩了。

#### 第三阶段：竞速级自主行驶

直接参考滑铁卢大学方案：

- [CL2-UWaterloo/f1tenth_ws](https://github.com/CL2-UWaterloo/f1tenth_ws)
- 配套赛道线生成：[CL2-UWaterloo/Raceline-Optimization](https://github.com/CL2-UWaterloo/Raceline-Optimization)

它已有一套很清晰的实车流程：

1. 用 `slam_toolbox` 驾驶车辆完成地图构建；
2. 清理地图；
3. 根据地图生成赛道线；
4. 使用粒子滤波进行定位；
5. 用 Pure Pursuit 沿赛道线行驶；
6. 再加入 Stanley 动态障碍规避；
7. 一点一点提升速度曲线。

该仓库声明可部署到物理 F1TENTH 车上，也能运行在仿真环境；作者团队曾展示约 25 km/h 的实车运行。对当前目标而言，不需要一开始追求这个速度，先稳定完成 1–2 m/s 的闭环自主行驶。

### 仿真与实车的推荐顺序

不要一装好车就把算法直接放上实车。建议：

1. 在 [f1tenth_gym](https://github.com/f1tenth/f1tenth_gym) 中跑通算法；
2. 用 [f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros) 验证 ROS 2 话题、坐标系和节点通信；
3. 实车架空测试 VESC、舵机和急停；
4. 实车限速到 `0.5 m/s`，测试遥控、`/scan`、`/odom`；
5. 以 `1.0–1.5 m/s` 跑墙壁跟随或 Follow-the-Gap；
6. 建图、定位、Pure Pursuit；
7. 最后才调赛道线、速度规划、MPC 或强化学习。

### ROS 版本建议

如果现在从头开始：

- **优先 ROS 2 Humble**：生态更长寿，适合 Orin Nano；
- 官方 F1TENTH 实车仓库中有相当一部分仍基于 **ROS 2 Foxy**，配置可参考，但不建议新项目锁死在 Foxy；
- 滑铁卢 `f1tenth_ws` 标注支持 ROS 2 Foxy 及以上，移植到 Humble 前需要逐包编译测试；
- 不建议新手从 ROS 1 Noetic 方案开工，除非加入的实验室已经固定使用 ROS 1。

### 最小可行代码清单

如果现在只收藏 6 个仓库，建议就是这六个：

1. [官方实车系统：f1tenth_system](https://github.com/f1tenth/f1tenth_system)
2. [官方 VESC 驱动：vesc](https://github.com/f1tenth/vesc)
3. [滑铁卢大学完整赛车栈：f1tenth_ws](https://github.com/CL2-UWaterloo/f1tenth_ws)
4. [官方仿真桥：f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros)
5. [官方课程实验：f1tenth_labs_openrepo](https://github.com/f1tenth/f1tenth_labs_openrepo)
6. [思岚 ROS 2 驱动：sllidar_ros2](https://github.com/Slamtec/sllidar_ros2)

---

## 十七、Orin Nano + RPLIDAR A2 + Flipsky VESC + ROS 2 Humble 工程

本仓库现已包含可落地的 ROS 2 Humble 工程骨架。它将上游开源代码与本车标定参数分离，默认只启动雷达和安全节点，必须显式设置 enable_vesc:=true 才会连接动力控制链。

### 工程入口

- [工程架构与目录](docs/ARCHITECTURE.md)
- [Orin Nano 安装指南](docs/INSTALL_ORIN.md)
- [首次启动与安全检查](docs/QUICKSTART.md)
- [VESC、舵机、里程计标定](docs/CALIBRATION.md)
- [从零到自主竞速路线图](docs/ROADMAP.md)
- [故障排查](docs/TROUBLESHOOTING.md)

### 最短安装路径

目标系统为 JetPack 6 / Ubuntu 22.04 / ARM64：

~~~bash
git clone https://github.com/pengliangtian06-commits/f1tenth-build-under-10000-rmb.git
cd f1tenth-build-under-10000-rmb
./scripts/setup_orin_humble.sh
~~~

连接 VESC 与 RPLIDAR 后，为它们生成稳定设备名：

~~~bash
./scripts/install_udev_rules.sh --vesc /dev/ttyACM0 --lidar /dev/ttyUSB0
./scripts/health_check.sh
~~~

默认安全启动，不连接 VESC：

~~~bash
source /opt/ros/humble/setup.bash
source ros2_ws/install/setup.bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py
~~~

只有在车轮架空、急停和失联保护均已验证后，才显式启用 VESC：

~~~bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py enable_vesc:=true
~~~

具体参数、操作顺序和验收条件以 docs 目录为准。软件 LiDAR 停车节点不能替代物理急停、遥控失联保护或动力断电。

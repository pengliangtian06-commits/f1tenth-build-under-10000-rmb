# 工程架构

## 目标硬件

- NVIDIA Jetson Orin Nano 开发套件或兼容载板
- JetPack 6 / Ubuntu 22.04
- ROS 2 Humble
- SLAMTEC RPLIDAR A2M12（串口 256000 baud）
- Flipsky VESC（USB 串口）
- 1/10 Ackermann 四驱短卡底盘
- 独立舵机 BEC、遥控失联保护、物理急停

如果 Orin Nano 使用第三方载板，应先核对载板供电范围、USB 拓扑和关机方式。工程不对电源硬件作自动判断。

## 目录

```text
f1tenth-build-under-10000-rmb/
├── README.md                         总体硬件、用途与开源方案
├── docs/
│   ├── ARCHITECTURE.md               本文件：结构与接口约定
│   ├── INSTALL_ORIN.md               Orin Nano 安装路线
│   ├── QUICKSTART.md                 首次上电与启动
│   ├── CALIBRATION.md                VESC、舵机、里程计标定
│   ├── ROADMAP.md                    仿真到竞速的阶段验收
│   └── TROUBLESHOOTING.md            常见故障
├── scripts/
│   ├── setup_orin_humble.sh          安装 ROS 2、导入核心依赖并构建
│   ├── install_udev_rules.sh         创建稳定串口设备名
│   ├── build_workspace.sh            重建工作区
│   ├── health_check.sh               环境与设备自检
│   └── import_algorithms.sh          可选导入滑铁卢算法仓库
├── upstream/
│   ├── core.repos                    核心驱动的固定分支
│   └── algorithms.repos              可选高校算法仓库
├── algorithms/                        可选参考代码，不参与核心工作区构建
└── ros2_ws/src/f1tenth_orin_bringup/
    ├── config/                       本车参数，不修改上游仓库
    ├── launch/                       车辆与建图统一入口
    └── f1tenth_orin_bringup/         附加安全节点
```

## 数据与控制链

```text
遥控 /teleop ──────────┐
自主算法 /drive ───────┼─ ackermann_mux ─ /ackermann_cmd ─ VESC ─ 电机/舵机
LiDAR 安全 /safety ────┘
       最高优先级

RPLIDAR ─ /scan ─ SLAM / Follow-the-Gap / Safety
VESC ─── /sensors/core ─ vesc_to_odom ─ /odom
TF: map → odom → base_link → laser
```

接口约定：

| 接口 | 类型 | 方向 |
|---|---|---|
| `/drive` | `ackermann_msgs/msg/AckermannDriveStamped` | 自主算法输入 |
| `/teleop` | 同上 | 遥控输入，优先级高于自主算法 |
| `/safety` | 同上 | LiDAR 停车输入，优先级最高 |
| `/ackermann_cmd` | 同上 | 仲裁后送给 VESC 转换节点 |
| `/scan` | `sensor_msgs/msg/LaserScan` | A2 雷达数据 |
| `/odom` | `nav_msgs/msg/Odometry` | VESC ERPM 粗里程计 |

## 安全边界

本工程的 `lidar_safety_stop` 在前向扇区发现近障碍，或雷达数据中断时，持续向最高优先级通道发布零速度指令。它不能提供安全等级认证，也不能替代：

- 遥控接收机失联后输出零油门/制动；
- 人可随时触发的遥控急停；
- 车上物理断开动力电池的开关或可拔回路；
- VESC Tool 内设置的电流、ERPM、温度与电压保护；
- 首次测试时架空车轮和现场安全员。

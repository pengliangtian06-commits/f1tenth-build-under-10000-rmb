# Orin Nano + ROS 2 Humble 安装

## 1. 基础系统

推荐使用 NVIDIA JetPack 6，对应 Ubuntu 22.04 和 ARM64。JetPack 5 的 Ubuntu 20.04 不适合原生 ROS 2 Humble；不要在同一系统里强行混装两套 Ubuntu 软件源。

安装前确认：

```bash
cat /etc/os-release
uname -m
df -h /
```

预期为 Ubuntu 22.04、`aarch64`，并建议至少保留 20 GB 空闲空间。系统时间必须正确，否则软件源证书与 ROS 2 通信可能异常。

## 2. 克隆本仓库

```bash
git clone https://github.com/pengliangtian06-commits/f1tenth-build-under-10000-rmb.git
cd f1tenth-build-under-10000-rmb
```

## 3. 自动安装核心环境

```bash
./scripts/setup_orin_humble.sh
```

脚本会：

1. 拒绝在非 Ubuntu 22.04 或非 ARM64 机器上执行；
2. 配置 ROS 2 官方软件源并安装 Humble Desktop；
3. 按 `upstream/core.repos` 导入 VESC、Ackermann 仲裁、遥控与思岚雷达驱动；
4. 用 `rosdep` 安装依赖；
5. 用 `colcon` 构建工作区。

其中固定使用：

- `f1tenth/vesc` 的 `humble` 分支；
- `f1tenth/teleop_tools` 的 `humble-devel` 分支；
- `f1tenth/ackermann_mux` 的 `foxy-devel` 分支（ROS 2 接口，需由本工程构建验证）；
- `Slamtec/sllidar_ros2` 的 `main` 分支。

## 4. 配置稳定设备名

只插 VESC，查看出现的设备：

```bash
ls -l /dev/ttyACM* /dev/ttyUSB* 2>/dev/null
```

记录设备名，拔掉 VESC；再只插 RPLIDAR，记录其设备名。两者都接回后执行，例如：

```bash
./scripts/install_udev_rules.sh --vesc /dev/ttyACM0 --lidar /dev/ttyUSB0
```

重新插拔设备并重新登录，然后检查：

```bash
ls -l /dev/f1tenth/vesc /dev/f1tenth/lidar
./scripts/health_check.sh
```

脚本优先用 USB 序列号区分设备；若转接板没有序列号，会退化为 VID/PID 规则。若两个设备恰好使用相同转接芯片且都无序列号，需要改用物理 USB 端口路径规则，不能直接接受生成的规则。

## 5. 每个终端加载环境

```bash
source /opt/ros/humble/setup.bash
source ros2_ws/install/setup.bash
```

可以在完成验证后把这两行加入自己的 shell 配置；首次调试阶段建议手工执行，避免混入其他 ROS 工作区。

## 6. 可选算法仓库

核心驱动跑通以后再执行：

```bash
./scripts/import_algorithms.sh
```

这会把滑铁卢大学 `f1tenth_ws` 和赛道线优化项目导入独立的 `algorithms/` 目录。它们原本面向 Foxy-era 环境，应当逐个包移植和测试；默认不进入 `ros2_ws/src`，因此不会破坏核心驱动构建。

# 首次启动与安全检查

## 启动前清单

- 四个车轮离地，底盘固定在稳固支架上；
- 动力电池旁有人可立即拔下物理急停；
- 遥控器已测试失联保护；
- 舵机由独立 BEC 供电，VESC/BEC/控制信号正确共地；
- VESC Tool 已设置电机、电池、电流、ERPM、温度和低压保护；
- 不在人员、宠物、玻璃和台阶附近测试；
- `vehicle.yaml` 初始限值仍保持保守设置。

## 1. 仅启动雷达和安全节点

默认不会连接 VESC：

```bash
source /opt/ros/humble/setup.bash
source ros2_ws/install/setup.bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py
```

另开终端验证：

```bash
ros2 topic hz /scan
ros2 topic echo /scan --once
ros2 run tf2_ros tf2_echo base_link laser
```

A2M12 正常时应持续输出 `/scan`；将纸板放到车头 0.6 m 内，应看到安全节点状态切换为 `obstacle`。拔掉雷达，应切换为 `scan-timeout`。

## 2. 检查 VESC，但暂不发运动命令

继续保持车轮离地：

```bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py enable_vesc:=true
```

检查：

```bash
ros2 topic hz /sensors/core
ros2 topic echo /sensors/core --once
ros2 topic list | sort
```

如果 VESC 固件协议不兼容、串口占用或权限错误，立即停止本阶段，不要用 `sudo ros2` 绕过权限。

## 3. 遥控器输入检查

先只检查原始摇杆：

```bash
ros2 run joy joy_node --ros-args --params-file \
  ros2_ws/src/f1tenth_orin_bringup/config/joy_teleop.yaml
ros2 topic echo /joy
```

确认轴编号和 LB 死人开关与 `joy_teleop.yaml` 相符。不同手柄或 RC 接收机转 USB 设备的映射通常不同，必须修改配置后再启用。

确认后，以最低速度启用完整遥控链：

```bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py \
  enable_vesc:=true enable_joy:=true
```

按住死人开关时轻推油门，确认轮子方向；轻打方向，确认转向方向和机械端点。出现反向、抖动、卡死、过流或异常声音时立刻松开死人开关并断开动力电池。

## 4. 低速落地

完成 `CALIBRATION.md` 后才能落地。首次限制：

- 遥控比例对应最高约 0.5 m/s；
- 平整封闭地面；
- 至少 3 m × 5 m 空间；
- 一人操作，一人握住物理急停；
- 先直线，再转向，最后才测试自动命令。

## 5. 建图

完成轮速与转向标定后：

```bash
ros2 launch f1tenth_orin_bringup mapping.launch.py \
  enable_vesc:=true enable_joy:=true
```

Orin 默认按无显示器运行，不启动 RViz。需要直接在车上显示时追加 `use_rviz:=true`；更推荐在同一局域网和 ROS_DOMAIN_ID 下的笔记本上运行 RViz。

以慢速绕场一周，尽量闭环回到起点。保存地图：

```bash
mkdir -p maps
ros2 run nav2_map_server map_saver_cli -f maps/test_track
```

# 故障排查

## 找不到 /dev/f1tenth/vesc 或 lidar

1. 用 lsusb 和 dmesg --follow 确认 USB 设备是否枚举；
2. 检查 /etc/udev/rules.d/99-f1tenth.rules；
3. 重新插拔设备；
4. 确认用户属于 dialout 组，并重新登录；
5. 不要用 sudo ros2 代替修复权限。

如果两个 USB 转串口没有序列号且 VID/PID 相同，应按物理端口路径创建规则，或更换带唯一序列号的转接板。

## RPLIDAR 无 /scan

- A2M12 默认使用 256000 baud；确认实际后缀不是 A2M7/A2M8；
- 确认雷达电机确实转动且供电稳定；
- 检查有源 USB Hub 供电；
- 确认端口没有被其他进程占用；
- 运行时查看 sllidar_node 输出，不要只看 RViz；
- 若扫描方向错误，再修改 inverted 或雷达机械朝向。

## VESC 无 /sensors/core

- 确认 VESC Tool 可以通过同一 USB 线读取硬件；
- 退出 VESC Tool，串口通常不能同时被两个程序占用；
- 检查固件协议与 ROS 驱动兼容性；
- 检查 USB 线是否为数据线；
- 先读取状态，确认正常后再发运动命令。

## 转向方向相反或不居中

不要调换电源线。按 CALIBRATION.md 修改：

- 直行中心：steering_angle_to_servo_offset；
- 方向：steering_angle_to_servo_gain 的正负；
- 端点：servo_min/max。

若机械结构顶死，应立即断电并先调整舵机臂和拉杆。

## /odom 方向或尺度错误

- 方向错误：检查电机方向与 ERPM 符号；
- 比例错误：重新拟合 speed_to_erpm_gain；
- 转弯航向错误：检查舵机 gain 符号和轴距；
- 高速误差大：轮胎打滑，需依赖 LiDAR 定位而非只调 ERPM 参数。

## SLAM 地图重影或错层

- 降速；
- 校正 base_link → laser；
- 检查时间同步和消息时间戳；
- 减少玻璃、阳光直射和运动障碍；
- 提高里程计标定精度；
- 确认 TF 树中没有两个节点同时发布同一变换。

## Orin 在加速时重启

这是供电问题，不是 ROS 参数问题。检查：

- 计算电源与动力电源是否按设计隔离；
- DC 稳压连续功率及瞬态余量；
- 插头接触、电线压降、保险和电池内阻；
- USB Hub 是否反向供电；
- Orin 系统日志中的欠压或异常关机信息。

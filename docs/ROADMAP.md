# 从零到自主竞速的路线图

每一阶段只有通过验收，才进入下一阶段。速度始终从低到高逐级增加。

| 阶段 | 目标 | 验收条件 | 主要代码 |
|---|---|---|---|
| 0 | 硬件安全 | 急停、失联、保险、BEC、VESC 保护全部实测 | VESC Tool、遥控器 |
| 1 | Orin 环境 | ROS 2 Humble、设备别名、工作区构建通过 | 本仓库 scripts |
| 2 | 传感器 | /scan 稳定，TF 正确，遮挡与超时可触发停车 | sllidar_ros2、安全节点 |
| 3 | 底盘控制 | 架空状态低速正反转、转向、死人开关正常 | vesc、ackermann_mux |
| 4 | 标定 | 直行距离误差 <10%，转向方向和端点正确 | 本仓库 config |
| 5 | 基础算法 | 0.5–1.0 m/s 完成墙随动和 Follow-the-Gap | 官方 F1TENTH Labs |
| 6 | 建图定位 | 闭环地图无明显错层，重复定位稳定 | slam_toolbox、粒子滤波 |
| 7 | 路点循迹 | 1.0–1.5 m/s 稳定完成 10 圈，无越界与急停 | Pure Pursuit / Stanley |
| 8 | 竞速优化 | 圈速可重复、动态速度规划、安全停车均通过 | Raceline、MPC 等 |

## 阶段 0：硬件安全

交付物：接线图、VESC 配置备份、遥控失联测试视频、急停检查表。没有这些记录，不进入自动驾驶。

## 阶段 1–2：软件与传感器

先运行无动力默认启动，记录：

~~~bash
ros2 topic list
ros2 topic hz /scan
ros2 run tf2_tools view_frames
~~~

测试雷达断开、USB Hub 重新上电和 Orin 重启后的设备名稳定性。

## 阶段 3–4：底盘与标定

先架空，再落地。建议保留以下 rosbag：

~~~bash
ros2 bag record /scan /odom /sensors/core /teleop /ackermann_cmd
~~~

用数据拟合 ERPM 与速度，记录左右转弯半径，并冻结一版 vehicle.yaml 作为基线。

## 阶段 5：基础反应式算法

推荐顺序：

1. Automatic Emergency Braking；
2. Wall Follow；
3. Follow-the-Gap；
4. 简单障碍绕行。

这类算法只依赖 /scan，容易隔离定位问题。输出统一发布到 /drive。

## 阶段 6–7：地图定位与循迹

参考：

- [slam_toolbox](https://github.com/SteveMacenski/slam_toolbox)
- [CL2-UWaterloo/f1tenth_ws](https://github.com/CL2-UWaterloo/f1tenth_ws)
- [CL2-UWaterloo/Raceline-Optimization](https://github.com/CL2-UWaterloo/Raceline-Optimization)

滑铁卢工作区应被视为高校参考实现。先在独立分支把所需包移植到 Humble，不要直接覆盖本工程核心启动与车辆标定。

## 阶段 8：竞速

先追求可重复性，再追求最快单圈。至少记录：

- 10 圈平均与标准差；
- 最大横向误差；
- 最小障碍距离；
- 急停触发次数；
- LiDAR 丢帧率；
- VESC 温度、峰值电流和电池最低电压；
- CPU/GPU 温度和节点端到端延迟。

只有连续 10 圈无人工接管，才逐级提升速度，每次增幅建议不超过 10–15%。

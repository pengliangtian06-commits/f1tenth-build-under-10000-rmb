# 标定指南

配置文件位于 ros2_ws/src/f1tenth_orin_bringup/config/vehicle.yaml。其中示例数字只用于安全起步，不是你的底盘最终参数。

## 0. 先用 VESC Tool 配置硬件保护

ROS 参数不能代替 VESC 固件保护。首次连接电机时：

1. 车轮架空；
2. 按电机类型完成 VESC 检测；
3. 先使用 2S 电池；
4. 电机电流先限制在约 20–25 A；
5. 设置电池电流、低电压、温度与 ERPM 上限；
6. 确认接收机失联保护和物理急停；
7. 备份 VESC 配置。

不同 Flipsky 硬件和固件版本可能使用不同协议。若 ROS 驱动无法读取 /sensors/core，应先确认固件兼容性，不能盲目升级或降级。

## 1. 轴距与雷达位姿

轴距是前后车轴中心之间的距离，单位米：

~~~yaml
vesc_to_odom_node:
  ros__parameters:
    wheelbase: 0.325
~~~

用卷尺实测，不使用商品页面的整车长度。雷达的 lidar_x/y/z 是从 base_link 到雷达扫描中心的距离，启动时可覆盖：

~~~bash
ros2 launch f1tenth_orin_bringup vehicle.launch.py \
  lidar_x:=0.20 lidar_y:=0.00 lidar_z:=0.18
~~~

## 2. 舵机中心与方向

关系式为：

~~~text
servo = steering_angle_to_servo_gain × steering_angle(rad)
        + steering_angle_to_servo_offset
~~~

标定方法：

1. 断开电机或架空全部车轮；
2. 机械上尽量把舵机臂和转向拉杆置中；
3. 找到车辆直行时的 servo 值，填入 steering_angle_to_servo_offset；
4. 用小角度命令分别向左、向右测试；
5. 如果命令方向相反，改变 gain 的正负号；
6. 测量多个转角点，用线性拟合求 gain；
7. 逐渐收紧 servo_min 和 servo_max，确保机械机构不会顶死。

初次测试配置将舵机限制在 0.35–0.65。不要直接照搬官方 0.15–0.85 范围。

## 3. ERPM 到车速

关系式为：

~~~text
ERPM = speed_to_erpm_gain × vehicle_speed(m/s) + speed_to_erpm_offset
~~~

推荐实测法：

1. 在直线地面标出 3–5 m 测试距离；
2. 以至少 3 个低速恒定 ERPM 分别通过；
3. 记录稳定段的 VESC ERPM、距离和时间；
4. 计算真实速度 v = distance / time；
5. 对 ERPM = gain × v + offset 做线性拟合；
6. 正向、反向分别检查，优先保证正向竞速区间；
7. 把结果写入 vehicle.yaml。

理论传动比和轮径可给初值，但轮胎膨胀、打滑与负载都会带来误差，最终应使用地面实测。

## 4. 转向角实测

简易圆周法：

1. 给定一个恒定低速与固定转向命令；
2. 让车完整绕圆；
3. 测量后轴中心轨迹半径 R；
4. 用自行车模型近似 steering_angle = atan(wheelbase / R)；
5. 对左右多个点分别测量，检查非对称和机械间隙。

若左右明显不对称，应先修正机械舵机臂、拉杆和 toe 角，不能只用软件硬凑一条直线。

## 5. 里程计验收

完成参数后：

- 直行 5 m，/odom 距离误差目标先控制在 10% 内；
- 左右各绕一圈，航向不应反向；
- 原地推动车辆时，VESC ERPM 里程计可能没有输出，这是正常限制；
- 急加速或打滑会使里程计明显漂移；
- 高级定位应融合 LiDAR 粒子滤波或 scan matching，不把 VESC 里程计当作绝对真值。

## 6. 标定记录模板

| 日期 | 电池 | 轮胎/齿比 | wheelbase | ERPM gain/offset | servo gain/offset | 左右端点 | 备注 |
|---|---|---|---:|---|---|---|---|
| YYYY-MM-DD | 2S | 待填 | 待填 | 待填 | 待填 | 待填 | 待填 |

每次更换电机、齿轮、轮胎、舵机臂或转向拉杆，都应重新验证相关标定。

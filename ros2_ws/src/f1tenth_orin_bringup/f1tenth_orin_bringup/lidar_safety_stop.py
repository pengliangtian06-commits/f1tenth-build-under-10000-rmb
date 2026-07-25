import math
from time import monotonic

from ackermann_msgs.msg import AckermannDriveStamped
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class LidarSafetyStop(Node):
    """Publish a high-priority zero-speed command while an obstacle is close."""

    def __init__(self):
        super().__init__('lidar_safety_stop')
        self.declare_parameter('stop_distance', 0.60)
        self.declare_parameter('forward_half_angle_deg', 30.0)
        self.declare_parameter('scan_timeout', 0.30)
        self.declare_parameter('output_topic', '/safety')

        output_topic = self.get_parameter('output_topic').value
        self.publisher = self.create_publisher(
            AckermannDriveStamped, output_topic, 10)
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.last_scan_time = None
        self.obstacle_detected = False
        self.last_reported_state = None
        self.create_timer(0.05, self.watchdog_callback)

    def scan_callback(self, scan):
        stop_distance = float(self.get_parameter('stop_distance').value)
        half_angle = math.radians(
            float(self.get_parameter('forward_half_angle_deg').value))

        nearest = math.inf
        angle = scan.angle_min
        for distance in scan.ranges:
            if -half_angle <= angle <= half_angle:
                if math.isfinite(distance) and scan.range_min < distance < nearest:
                    nearest = distance
            angle += scan.angle_increment

        self.last_scan_time = monotonic()
        self.obstacle_detected = nearest < stop_distance

    def watchdog_callback(self):
        scan_timeout = float(self.get_parameter('scan_timeout').value)
        scan_stale = (
            self.last_scan_time is None or
            monotonic() - self.last_scan_time > scan_timeout
        )
        stop_active = scan_stale or self.obstacle_detected

        if stop_active:
            command = AckermannDriveStamped()
            command.header.stamp = self.get_clock().now().to_msg()
            command.header.frame_id = 'base_link'
            command.drive.speed = 0.0
            command.drive.acceleration = -5.0
            command.drive.steering_angle = 0.0
            self.publisher.publish(command)

        state = 'scan-timeout' if scan_stale else (
            'obstacle' if self.obstacle_detected else 'clear')
        if state != self.last_reported_state:
            self.get_logger().warn(f'LiDAR safety state: {state}')
            self.last_reported_state = state


def main(args=None):
    rclpy.init(args=args)
    node = LidarSafetyStop()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

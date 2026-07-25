from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    share = Path(get_package_share_directory('f1tenth_orin_bringup'))

    enable_vesc = LaunchConfiguration('enable_vesc')
    enable_joy = LaunchConfiguration('enable_joy')
    lidar_port = LaunchConfiguration('lidar_port')
    lidar_x = LaunchConfiguration('lidar_x')
    lidar_y = LaunchConfiguration('lidar_y')
    lidar_z = LaunchConfiguration('lidar_z')

    vesc_config = str(share / 'config' / 'vehicle.yaml')
    mux_config = str(share / 'config' / 'mux.yaml')
    joy_config = str(share / 'config' / 'joy_teleop.yaml')
    safety_config = str(share / 'config' / 'safety.yaml')

    return LaunchDescription([
        DeclareLaunchArgument(
            'enable_vesc', default_value='false',
            description='Connect to VESC and allow command path; false is the safe default.'),
        DeclareLaunchArgument(
            'enable_joy', default_value='false',
            description='Start Linux joystick and joy_teleop nodes.'),
        DeclareLaunchArgument(
            'lidar_port', default_value='/dev/f1tenth/lidar'),
        DeclareLaunchArgument('lidar_x', default_value='0.20'),
        DeclareLaunchArgument('lidar_y', default_value='0.00'),
        DeclareLaunchArgument('lidar_z', default_value='0.18'),

        Node(
            package='sllidar_ros2',
            executable='sllidar_node',
            name='sllidar_node',
            output='screen',
            parameters=[{
                'channel_type': 'serial',
                'serial_port': lidar_port,
                'serial_baudrate': 256000,
                'frame_id': 'laser',
                'inverted': False,
                'angle_compensate': True,
                'scan_mode': 'Sensitivity',
            }],
        ),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_laser',
            arguments=[
                '--x', lidar_x, '--y', lidar_y, '--z', lidar_z,
                '--yaw', '0.0', '--pitch', '0.0', '--roll', '0.0',
                '--frame-id', 'base_link', '--child-frame-id', 'laser',
            ],
        ),
        Node(
            package='f1tenth_orin_bringup',
            executable='lidar_safety_stop',
            name='lidar_safety_stop',
            output='screen',
            parameters=[safety_config],
        ),

        Node(
            package='vesc_driver',
            executable='vesc_driver_node',
            name='vesc_driver_node',
            output='screen',
            parameters=[vesc_config],
            condition=IfCondition(enable_vesc),
        ),
        Node(
            package='vesc_ackermann',
            executable='ackermann_to_vesc_node',
            name='ackermann_to_vesc_node',
            parameters=[vesc_config],
            remappings=[('ackermann_cmd', '/ackermann_cmd')],
            condition=IfCondition(enable_vesc),
        ),
        Node(
            package='vesc_ackermann',
            executable='vesc_to_odom_node',
            name='vesc_to_odom_node',
            parameters=[vesc_config],
            condition=IfCondition(enable_vesc),
        ),
        Node(
            package='ackermann_mux',
            executable='ackermann_mux',
            name='ackermann_mux',
            output='screen',
            parameters=[mux_config],
            remappings=[('ackermann_cmd_out', '/ackermann_cmd')],
            condition=IfCondition(enable_vesc),
        ),

        Node(
            package='joy',
            executable='joy_node',
            name='joy',
            parameters=[joy_config],
            condition=IfCondition(enable_joy),
        ),
        Node(
            package='joy_teleop',
            executable='joy_teleop',
            name='joy_teleop',
            parameters=[joy_config],
            condition=IfCondition(enable_joy),
        ),
    ])

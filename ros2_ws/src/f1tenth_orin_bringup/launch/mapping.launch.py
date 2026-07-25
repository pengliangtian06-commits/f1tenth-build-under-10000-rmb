from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    bringup_share = Path(get_package_share_directory('f1tenth_orin_bringup'))
    slam_share = Path(get_package_share_directory('slam_toolbox'))

    return LaunchDescription([
        DeclareLaunchArgument('enable_vesc', default_value='false'),
        DeclareLaunchArgument('enable_joy', default_value='false'),
        DeclareLaunchArgument(
            'use_rviz', default_value='false',
            description='Start RViz on the vehicle; normally false for headless Orin.'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                str(bringup_share / 'launch' / 'vehicle.launch.py')),
            launch_arguments={
                'enable_vesc': LaunchConfiguration('enable_vesc'),
                'enable_joy': LaunchConfiguration('enable_joy'),
            }.items(),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                str(slam_share / 'launch' / 'online_async_launch.py')),
            launch_arguments={
                'slam_params_file': str(
                    bringup_share / 'config' / 'slam_toolbox.yaml'),
                'use_sim_time': 'false',
            }.items(),
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            condition=IfCondition(LaunchConfiguration('use_rviz')),
        ),
    ])

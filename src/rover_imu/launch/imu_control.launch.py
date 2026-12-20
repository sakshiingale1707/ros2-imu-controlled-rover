from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    imu_serial_node = Node(
        package='rover_imu',
        executable='imu_serial_node',
        name='imu_serial_node',
        output='screen'
    )

    imu_to_cmd_node = Node(
        package='rover_imu',
        executable='imu_to_cmd',
        name='imu_to_cmd',
        output='screen'
    )

    return LaunchDescription([
        imu_serial_node,
        imu_to_cmd_node
    ])

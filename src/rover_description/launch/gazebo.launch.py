from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    # Find the installed rover_description package
    pkg_path = get_package_share_directory('rover_description')

    # Rover URDF
    urdf_file = os.path.join(
        pkg_path,
        'urdf',
        'rover.urdf'
    )

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    # Maze world
    world_file = os.path.join(
        pkg_path,
        'worlds',
        'rover_maze.world'
    )

    # Gazebo launch file
    gazebo_launch = os.path.join(
        get_package_share_directory('gazebo_ros'),
        'launch',
        'gazebo.launch.py'
    )

    return LaunchDescription([

        # Start Gazebo with the maze world
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch),
            launch_arguments={
                'world': world_file
            }.items()
        ),

        # Publish robot description and TF
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            parameters=[
                {'robot_description': robot_description}
            ]
        ),

        # Spawn the rover into Gazebo
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
arguments=[
    '-topic',
    'robot_description',
    '-entity',
    'demo_rover',
    '-x',
    '-6.5',
    '-y',
    '-4.5',
    '-z',
    '0.5'
],          
  output='screen'
        )
    ])

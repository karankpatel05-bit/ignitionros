import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'custom_nav2_sim'
    pkg_share = get_package_share_directory(pkg_name)

    world_path = os.path.join(pkg_share, 'worlds', 'custom_world.sdf')
    urdf_path = os.path.join(pkg_share, 'urdf', 'custom_robot.xacro')
    bridge_config = os.path.join(pkg_share, 'config', 'bridge.yaml')

    sim_time = LaunchConfiguration('use_sim_time', default='true')

    ign_gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': f'-r {world_path}'}.items()
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='both',
        parameters=[
            {'use_sim_time': sim_time},
            {'robot_description': Command(['xacro ', urdf_path])}
        ]
    )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'custom_robot',
            '-topic', 'robot_description',
            '-x', '0', '-y', '0', '-z', '0.2'
        ],
        output='screen'
    )

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[{'config_file': bridge_config}, {'use_sim_time': sim_time}],
        output='screen'
    )

    dynamic_obs_node = Node(
        package='custom_nav2_sim',
        executable='dynamic_obstacle.py',
        name='dynamic_obstacle_node',
        output='screen'
    )

    return LaunchDescription([
        ign_gazebo,
        robot_state_publisher,
        spawn_robot,
        bridge,
        dynamic_obs_node
    ])

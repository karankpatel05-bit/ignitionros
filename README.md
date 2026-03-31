# Ignition ROS 2 Custom Nav2 Simulation

A complete, custom ROS 2 package (`custom_nav2_sim`) demonstrating Nav2 integration with an Ignition Gazebo (Fortress) simulation.

## Overview
This repository contains a full simulation setup featuring:
* **Custom Differential-Drive Robot**: Configured via URDF/Xacro with 2D Lidar and IMU sensors using `ignition-gazebo-diff-drive-system` and sensor plugins.
* **Expanded Custom World**: A large 20m x 20m simulated room (`worlds/custom_world.sdf`) equipped with diverse static obstacles (pillars, L-walls, box clusters).
* **Multiple Dynamic Obstacles**: Includes a red cylinder oscillating horizontally and a blue box oscillating vertically, demonstrating Nav2's real-time local costmap evasion capabilities.
* **Auto-Generated Navigation Map**: High-resolution (0.05m/px) Nav2 compatible 2D maps (`maps/custom_map.yaml` and `.pgm`).
* **ROS-Gazebo Bridge**: Fully configured `ros_gz_bridge` mapping topics for telemetry, `/cmd_vel`, `/scan`, and transforming TF data.

## Installation & Build
This package targets **ROS 2 Humble** and **Ignition Fortress**.
Ensure you have the required dependencies:
```bash
sudo apt update
sudo apt install ros-humble-ros-gz ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-xacro
```

Clone the repository and build it:
```bash
git clone https://github.com/karankpatel05-bit/ignitionros.git
cd ignitionros
colcon build --symlink-install
```

## Running the Simulation

**1. Launch the Simulation (Terminal 1)**
Source your workspace and launch the Ignition simulation along with the robot states and dynamic obstacle controls.
```bash
source install/setup.bash
ros2 launch custom_nav2_sim sim.launch.py
```

**2. Launch Nav2 & RViz (Terminal 2)**
Source your workspace and bring up the Navigation 2 stack.
```bash
source install/setup.bash
ros2 launch custom_nav2_sim nav.launch.py
```

## How to Navigate
1. When RViz2 opens, click **"2D Pose Estimate"** in the top toolbar.
2. Click on the center of the map (coordinates `0,0`) and drag to set the robot's initial orientation. This resolves TF tree initialization from AMCL.
3. Click **"Nav2 Goal"** and select a free destination on the map.
4. Watch the robot autonomously plan a path and physically alter its trajectory dynamically in real-time to avoid the colliding moving obstacles!

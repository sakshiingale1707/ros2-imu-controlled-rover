# ROS 2 IMU Controlled Rover

A four-wheel rover project integrating an Arduino-based MPU6050 IMU controller with ROS 2 and Gazebo simulation.

## Demo

### Hardware Demonstration

![Arduino Controller Demo](media/arduino-controller-demo.gif)

[▶ Watch the Full Demonstration Video](media/arduino-controller-demo.mp4)

## Project Overview

This project explores controlling a rover using an Arduino and an MPU6050 inertial measurement unit (IMU), integrated with ROS 2.

The workspace contains:

- **Rover Description:** Robot URDF model and simulation environment.
- **IMU Control:** ROS 2 Python nodes for serial IMU communication and rover movement commands.
- **Gazebo Simulation:** Simulated rover environment.

## Hardware

- Arduino Nano
- MPU6050 IMU sensor
- Four-wheel rover model

## Software

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo
- Python

## ROS 2 Packages

| Package | Description |
|---|---|
| `rover_description` | Rover URDF, RViz visualization and Gazebo simulation |
| `rover_imu` | Arduino IMU serial communication and rover control |

## Workspace Structure

```text
rover_ws/
├── media/
│   ├── arduino-controller-demo.gif
│   └── arduino-controller-demo.mp4
├── src/
│   ├── rover_description/
│   │   ├── launch/
│   │   ├── urdf/
│   │   └── worlds/
│   └── rover_imu/
│       ├── launch/
│       └── rover_imu/
└── README.md
```

## Build

```bash
cd ~/rover_ws
colcon build
source install/setup.bash
```

## Launch

The IMU control launch file is:

```bash
ros2 launch rover_imu imu_control.launch.py
```

For simulation and visualization, the launch files are available in the `rover_description` package.

## Project Status

The project demonstrates the integration of Arduino-based IMU input, ROS 2 control nodes, and rover simulation.

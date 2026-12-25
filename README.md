# Virtual Testing – Autonomous Drone Simulation

A simulation and testing environment for developing, validating, and debugging autonomous drone systems in GPS-denied environments using ArduPilot SITL and Gazebo.

## Overview

This repository contains the simulation configurations, scripts, and supporting files used for virtual testing of autonomous drone systems.

The primary objective is to develop and test drone navigation, environmental perception, localization, and autonomous flight capabilities in controlled simulation environments before deploying them on physical hardware.

The simulation environment uses ArduPilot Software-in-the-Loop (SITL) integrated with Gazebo to simulate drone dynamics, sensors, and environmental interactions.

## Objectives

- Develop and test autonomous drone navigation.
- Simulate GPS-denied environments.
- Evaluate drone localization and SLAM performance.
- Test sensor data acquisition and processing.
- Validate drone behaviour in simulated rescue environments.
- Debug flight-control and motor-response issues before hardware deployment.

## Technology Stack

| Component | Technology |
|---|---|
| Flight Controller Simulation | ArduPilot SITL |
| Robotics Simulation | Gazebo |
| Communication Protocol | MAVLink |
| Ground Control Station | MAVProxy / QGroundControl |
| Programming Language | Python |
| Operating System | Ubuntu Linux |
| Simulation Interface | ArduPilot Gazebo Plugin |
| Localization and Mapping | SLAM-based approaches |

## Repository Structure

```text
virtual-testing/
│
├── patches/
│   └── ArduPilot and simulation-related patches
│
├── simulation/
│   ├── ardupilot_gazebo/
│   │   ├── models/
│   │   │   └── iris_with_gimbal/
│   │   │       └── model.sdf
│   │   │
│   │   └── worlds/
│   │       └── iris_rescue_maze_optimized.sdf
│   │
│   └── ...
│
├── compare_slam_groundtruth.py
│
├── imu_logger.py
│
└── README.md
```

### Directory Description

**patches/**

Contains modifications and patches related to the simulation environment and supporting software.

**simulation/**

Contains the Gazebo simulation environment, including drone models, world files, and simulation configurations.

**compare_slam_groundtruth.py**

Python utility for comparing SLAM-generated position estimates against ground-truth position data.

**imu_logger.py**

Python utility for collecting and logging IMU data for analysis and debugging.

## Simulation Environment

The simulation currently uses a modified Iris quadcopter model with a gimbal configuration and a custom rescue maze environment.

### Main Components

- **Drone Model:** Iris quadcopter with gimbal.
- **Simulation World:** Optimized rescue maze environment.
- **Flight Controller:** ArduCopter SITL.
- **Physics Simulation:** Gazebo.
- **Communication:** MAVLink between ArduPilot and the simulation environment.

## Prerequisites

The following software is required:

- Ubuntu Linux
- ArduPilot
- Gazebo
- ArduPilot Gazebo Plugin
- MAVProxy
- Python 3
- Git

Ensure that ArduPilot SITL and the Gazebo plugin are installed and configured correctly before starting the simulation.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/roshnipalaskar7-sys/virtual-testing.git
```

Navigate into the repository:

```bash
cd virtual-testing
```

### 2. Configure ArduPilot

Navigate to your ArduPilot installation:

```bash
cd ~/Virtual_Testing/ardupilot
```

Ensure that the ArduPilot SITL environment is configured and built.

### 3. Configure the Gazebo Plugin

The simulation uses the ArduPilot Gazebo plugin to establish communication between the simulated drone and ArduPilot SITL.

Ensure that the plugin is installed and that Gazebo can locate it.

## Running the Simulation

The simulation requires two main processes: Gazebo and ArduPilot SITL.

### Step 1: Start Gazebo

Open a terminal and navigate to the simulation environment:

```bash
cd ~/Virtual_Testing/simulation/ardupilot_gazebo
```

Launch the rescue maze world:

```bash
gz sim -v 1 -r worlds/iris_rescue_maze_optimized.sdf
```

### Step 2: Start ArduPilot SITL

Open another terminal:

```bash
cd ~/Virtual_Testing/ardupilot
```

Launch ArduCopter SITL:

```bash
./Tools/autotest/sim_vehicle.py \
-v ArduCopter \
-f gazebo-iris \
--model JSON \
--map \
--console \
--no-rebuild
```

This starts the ArduCopter SITL instance and connects it to the Gazebo simulation through the ArduPilot Gazebo plugin.

### Step 3: Ground Control and Telemetry

MAVProxy provides a command-line interface for monitoring the simulated vehicle.

Useful commands:

```bash
status
```

Check vehicle telemetry and system status.

```bash
mode STABILIZE
```

Set the flight mode.

```bash
param show FRAME_CLASS
```

Inspect a flight-controller parameter.

## SLAM and Sensor Data Analysis

The repository also includes Python utilities for evaluating sensor data and localization performance.

### SLAM vs Ground Truth

`compare_slam_groundtruth.py` is intended to compare estimated SLAM trajectories with ground-truth position data.

This analysis can help evaluate:

- Position estimation accuracy.
- Trajectory drift.
- Localization errors.
- Differences between estimated and reference trajectories.

### IMU Data Logging

`imu_logger.py` is used for collecting IMU measurements.

IMU data can be useful for:

- Understanding vehicle motion.
- Analysing acceleration and angular velocity.
- Investigating sensor behaviour.
- Debugging localization and state-estimation problems.

Refer to the individual Python scripts for their specific input requirements and execution instructions.

## Development and Testing Workflow

The general development workflow is:

1. Configure the Gazebo environment.
2. Launch the simulated drone.
3. Establish communication with ArduPilot SITL.
4. Verify telemetry and sensor data.
5. Test flight-controller behaviour.
6. Evaluate localization and SLAM performance.
7. Analyse logs and compare estimated trajectories against ground truth.
8. Modify configurations and repeat testing.

## Future Development

Planned areas of development include:

- Improved GPS-denied navigation.
- SLAM-based localization.
- Sensor fusion and state estimation.
- Autonomous waypoint navigation.
- Rescue-environment exploration.
- Trajectory accuracy and drift analysis.
- Integration with physical drone hardware.

## Contributing

Contributions, suggestions, and improvements are welcome.

When contributing:

1. Create a separate branch for your changes.
2. Keep simulation configurations organized.
3. Document new scripts and dependencies.
4. Test changes before submitting a pull request.

## License

Add the appropriate open-source license before distributing or reusing this project.

---

**Project:** Virtual Testing  
**Focus:** Autonomous Drone Simulation and GPS-Denied Navigation  
**Simulation:** ArduPilot SITL + Gazebo


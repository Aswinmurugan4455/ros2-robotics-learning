# ROS 2 Robotics Learning

### Building Practical Skills in Robotics Software Development

Welcome to my hands-on robotics development journey!

This repository documents my practical learning and engineering projects using **ROS 2 Humble, Python, C++, URDF, Xacro, TF2, and Gazebo Simulation**.

My objective is to develop strong foundations in robotics software engineering, robot modeling, simulation, sensor integration, and autonomous robotic systems through practical implementation.

---

## Technical Environment

| Component | Details |
|---|---|
| Operating System | Ubuntu 22.04.5 LTS |
| ROS Distribution | ROS 2 Humble |
| Python | 3.10 |
| Architecture | x86_64 |
| Robot | AswinBot |
| Simulation | Gazebo Sim |
| Visualization | RViz2 |
| Version Control | Git and GitHub |

## Learning Roadmap

My learning journey is organized into 13 phases, progressing from programming fundamentals to autonomous robotics development.

| Phase | Subject | Status |
|---|---|---|
| 01 | Python Fundamentals | Completed |
| 02 | Linux, Git and GitHub | Completed |
| 03 | ROS 2 Fundamentals | Completed |
| 04 | URDF, Xacro and TF2 | Completed |
| 05 | Gazebo Simulation | 7/8 lessons |
| 06 | ROS 2 Control and Robot Manipulation | Upcoming |
| 07 | Navigation2 and SLAM | Upcoming |
| 08 | Sensors and Hardware Integration | Upcoming |
| 09 | Advanced ROS 2 | Upcoming |
| 10 | Computer Vision with OpenCV | Upcoming |
| 11 | AI/ML for Robotics | Upcoming |
| 12 | Autonomous Robotics Projects | Upcoming |
| 13 | Portfolio and Job Preparation | Upcoming |

---

# Projects and Practical Work

## Phase 3 — ROS 2 Fundamentals

**Project: AswinBot ROS 2 Communication System**

Developed a ROS 2 Python package demonstrating fundamental robot communication mechanisms.

### Implemented Features

- ROS 2 node creation and management
- Publisher and subscriber communication
- Runtime parameter configuration
- Service server and client implementation
- Action server and client implementation
- Action feedback and result handling
- Action goal cancellation
- Integration testing

### ROS 2 Architecture

| Component | Node |
|---|---|
| Status Publisher | `/aswinbot_status` |
| Status Subscriber | `/aswinbot_subscriber` |
| Service Server | `/aswinbot_service_server` |
| Service Client | `/aswinbot_service_client` |
| Action Server | `/aswinbot_action_server` |
| Action Client | `/aswinbot_action_client` |

### Communication Interfaces

| Type | Interface | Purpose |
|---|---|---|
| Topic | `/aswinbot/status` | Robot status publishing |
| Service | `/aswinbot/check_status` | Robot status checking |
| Action | `/aswinbot/fibonacci` | Fibonacci execution with feedback and cancellation |

### Parameters

| Parameter | Default |
|---|---|
| `robot_name` | `AswinBot` |
| `speed` | `0.5` |

### Build and Run

```bash
cd ~/ros2-robotics-learning/phase_03_ros2_fundamentals/ros2_ws

colcon build
source install/setup.bash
```

Run individual nodes in separate terminals after sourcing the workspace:

```bash
ros2 run my_robot aswinbot_status
ros2 run my_robot aswinbot_subscriber
ros2 run my_robot aswinbot_service_server
ros2 run my_robot aswinbot_action_server
```

Test the service:

```bash
ros2 service call /aswinbot/check_status std_srvs/srv/Trigger "{}"
```

Run the action client:

```bash
ros2 run my_robot aswinbot_action_client
```

Inspect the ROS 2 graph:

```bash
ros2 node list
ros2 topic list
ros2 service list
ros2 action list
```

---

## Phase 4 — URDF, Xacro and TF2

**Project: AswinBot Robot Description**

Developed a complete robot description using URDF and Xacro, with coordinate frame visualization through TF2 and RViz2.

### Robot Components

- `base_link` — Main robot chassis
- `left_wheel_link` — Left wheel
- `right_wheel_link` — Right wheel
- `camera_link` — Camera mounting frame
- `lidar_link` — LiDAR mounting frame

### Implemented Features

- Robot links and joints
- Fixed, revolute and continuous joints
- Joint origins, axes and limits
- Visual and collision geometry
- Inertial properties
- Xacro properties and reusable macros
- Camera and LiDAR mounting frames
- TF2 coordinate frame transformations
- Robot state publishing
- Interactive joint control
- RViz2 visualization
- Automated launch file

### Technologies

| Technology | Application |
|---|---|
| URDF | Robot description |
| Xacro | Reusable robot models |
| TF2 | Coordinate frame transformations |
| robot_state_publisher | Robot transform publishing |
| joint_state_publisher_gui | Interactive joint control |
| RViz2 | Robot visualization |

### Build and Launch

```bash
cd ~/ros2-robotics-learning/phase_04_urdf_xacro_tf2/final_project/ros2_ws

colcon build
source install/setup.bash

ros2 launch aswinbot_description display.launch.py
```

Validate the robot description:

```bash
cd src/aswinbot_description/urdf

xacro aswinbot.urdf.xacro -o /tmp/aswinbot.urdf

check_urdf /tmp/aswinbot.urdf
```

---

## Phase 5 — Gazebo Simulation

<sub>Progress: 7/8 lessons completed — Final project in progress</sub>

**Project: AswinBot Gazebo Simulation and Sensor Integration**

This phase focuses on bringing the AswinBot robot into a simulated environment and integrating simulated sensors with ROS 2.

### Implemented Work

**1. Gazebo Fundamentals**

- Gazebo Sim environment setup
- Understanding SDF world descriptions
- World structure and physics
- Robot spawning and simulation testing

**2. Robot Simulation**

- AswinBot model integration
- Robot spawning in Gazebo
- Gravity and physics testing
- Robot stability and inertial property corrections
- Wheel and caster configuration

**3. Simulated Sensors**

- GPU LiDAR sensor integration
- Camera sensor integration
- Sensor configuration and output inspection

**4. LiDAR Verification**

Verified the simulated LiDAR sensor and its scan output.

| Property | Value |
|---|---|
| Sensor | GPU LiDAR |
| Topic | `/lidar/scan` |
| Gazebo message type | `ignition.msgs.LaserScan` |
| Field of view | 360° |
| Samples | 360 |
| Update rate | 10 Hz |
| Range | 0.1–10 m |

**5. Camera Verification**

Verified camera image publishing in Gazebo.

| Property | Value |
|---|---|
| Topic | `/camera/image` |
| Gazebo message type | `ignition.msgs.Image` |
| Resolution | 640 × 480 |
| Encoding | RGB8 |

**6. ROS 2 and Gazebo Integration**

Integrated simulated sensor data with ROS 2 using `ros_gz_bridge`.

Verified ROS 2 sensor topics:

| ROS 2 Topic | Message Type | Status |
|---|---|---|
| `/lidar/scan` | `sensor_msgs/msg/LaserScan` | Verified |
| `/camera/image` | `sensor_msgs/msg/Image` | Verified |

Camera image frames and LiDAR measurements were successfully received through ROS 2.

### Simulation World Files

- `aswinbot_warehouse.sdf` — Warehouse simulation environment
- `gravity_test.sdf` — Physics and gravity testing environment

### Current Development

**AswinBot Independent Simulation Final Project**

The final project is currently underway.

The objective is to independently integrate the robot model, simulation environment, physics, sensors, and ROS 2 communication into one working robotic simulation.

The project will include implementation, integration testing, validation, and technical documentation.

---

# Repository Structure

```text
ros2-robotics-learning/
│
├── README.md
│
├── phase_03_ros2_fundamentals/
│   └── ros2_ws/
│       └── src/
│           └── my_robot/
│               ├── my_robot/
│               ├── package.xml
│               └── setup.py
│
├── phase_04_urdf_xacro_tf2/
│   ├── ros2_ws/
│   └── final_project/
│       ├── README.md
│       └── ros2_ws/
│           └── src/
│               └── aswinbot_description/
│                   ├── urdf/
│                   ├── launch/
│                   └── rviz/
│
└── phase_05_gazebo_simulation/
    ├── worlds/
    │   ├── aswinbot_warehouse.sdf
    │   └── gravity_test.sdf
    └── ...
```

The repository structure will continue expanding as new phases and projects are implemented.

---

# Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python, C++ |
| Robotics Middleware | ROS 2 Humble |
| Robot Modeling | URDF, Xacro |
| Coordinate Frames | TF2 |
| Simulation | Gazebo Sim |
| Visualization | RViz2 |
| Sensors | LiDAR, Camera |
| Communication | Topics, Services, Actions |
| Integration | ros_gz_bridge |
| Operating System | Ubuntu Linux |
| Version Control | Git, GitHub |

---

# Current Learning Progress

- [x] Phase 1 — Python Fundamentals
- [x] Phase 2 — Linux, Git and GitHub
- [x] Phase 3 — ROS 2 Fundamentals
- [x] Phase 4 — URDF, Xacro and TF2
- [ ] Phase 5 — Gazebo Simulation (7/8 lessons)
- [ ] Phase 6 — ROS 2 Control and Robot Manipulation
- [ ] Phase 7 — Navigation2 and SLAM
- [ ] Phase 8 — Sensors and Hardware Integration
- [ ] Phase 9 — Advanced ROS 2
- [ ] Phase 10 — Computer Vision with OpenCV
- [ ] Phase 11 — AI/ML for Robotics
- [ ] Phase 12 — Autonomous Robotics Projects
- [ ] Phase 13 — Portfolio and Job Preparation

---

# About Me

I'm Aswin Murugan, an engineering professional working toward a career in robotics software development.

I enjoy learning through practical implementation, debugging, experimentation, and building robotic systems from the ground up.

My current technical focus is ROS 2, robot modeling, Gazebo simulation, sensor integration, and autonomous robotics.

### Connect

- GitHub: [@Aswinmurugan4455](https://github.com/Aswinmurugan4455)

---

**Building, testing, debugging, and learning — one robotics project at a time.**

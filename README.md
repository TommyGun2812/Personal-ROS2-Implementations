# Personal ROS2 Implementations

Personal workspace packages created to practice, and document ROS 2 patterns across C++ and Python. Everything here is evolving alongside my robotics work, so expect pragmatic baselines rather than frozen production crates.

## Structure

- `cpp_packages/minimal_talker_listener_cpp` — `ament_cmake` publisher/subscriber baseline (`talker.cpp`, `listener.cpp`).
- `python_packages/minimal_talker_listener` — `ament_python` publisher/subscriber with launch file (`talker_listener.launch.py`) and `ament_lint` tests.

## Setup and Build

Source your ROS 2 distro first, install dependencies from the workspace root, and build with symlink install:

rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash

## Run

ros2 run minimal_talker_listener_cpp talker
ros2 launch minimal_talker_listener talker_listener.launch.py

## Notes

- Intended as a living reference for people getting oriented in ROS 2; APIs and folder conventions may change as new packages are added.
- Verify distro compatibility, QoS settings, and licensing headers before reusing snippets in production.

import os 
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch.actions import GroupAction
from launch_ros.actions import PushRosNamespace

def generate_launch_description(): 
    package = "motor_sim"

    group1_ns = "group1"
    group2_ns = "group2"
    group3_ns = "group3"

    motor_sp_launch_1 = IncludeLaunchDescription(
            PythonLaunchDescriptionSource([os.path.join(
                get_package_share_directory(package), 'launch'),
                "/motor_launch.py"])
    )

    motor_sp_launch_2 = IncludeLaunchDescription(
            PythonLaunchDescriptionSource([os.path.join(
                get_package_share_directory(package), 'launch'),
                "/motor_launch.py"])
    )

    motor_sp_launch_3 = IncludeLaunchDescription(
            PythonLaunchDescriptionSource([os.path.join(
                get_package_share_directory(package), 'launch'),
                "/motor_launch.py"])
    )

    motor_control_group1 = GroupAction(
            actions=[PushRosNamespace(group1_ns), 
                     motor_sp_launch_1]
    )

    motor_control_group2 = GroupAction(
        actions=[PushRosNamespace(group2_ns),
                 motor_sp_launch_2]
    )

    motor_control_group3 = GroupAction(
        actions=[PushRosNamespace(group3_ns), 
                 motor_sp_launch_3]
    )

    l_d  = LaunchDescription([motor_control_group1, motor_control_group2, motor_control_group3])
    return l_d
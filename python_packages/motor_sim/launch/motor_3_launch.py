import os
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch.actions import GroupAction
from launch_ros.actions import PushRosNamespace

def generate_launch_description():
    package = "motor_sim"
    launch_file = "motor_launch.py"

    group_1_ns = "group_1"
    group_2_ns = "group_2"
    group_3_ns = "group_3"

    packge_directory = get_package_share_directory(package
                                                   )
    launch_file_path = os.path.join(packge_directory, "launch", launch_file)

    launch_source1 = PythonLaunchDescriptionSource(launch_file_path)
    launch_source2 = PythonLaunchDescriptionSource(launch_file_path)
    launch_source3 = PythonLaunchDescriptionSource(launch_file_path)

    motor_sp_launch_1 = IncludeLaunchDescription(launch_source1)
    motor_sp_launch_2 = IncludeLaunchDescription(launch_source2)
    motor_sp_launch_3 = IncludeLaunchDescription(launch_source3)

    motor_control_group1 = GroupAction(
            actions=[PushRosNamespace(group_1_ns), 
                     motor_sp_launch_1]
    )

    motor_control_group2 = GroupAction(
            actions=[PushRosNamespace(group_2_ns), 
                     motor_sp_launch_2]
    )

    motor_control_group3 = GroupAction(
            actions=[PushRosNamespace(group_3_ns), 
                     motor_sp_launch_3]
    )

    l_d = LaunchDescription([motor_control_group1, motor_control_group2, motor_control_group3])

    return l_d

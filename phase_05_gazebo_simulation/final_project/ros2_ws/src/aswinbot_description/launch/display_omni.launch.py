from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    pkg_share = FindPackageShare('aswinbot_description')
    xacro_file = PathJoinSubstitution([
	pkg_share,
	'urdf',
	'aswinbot_omni.urdf.xacro'
    ])

    robot_description = Command(['xacro ', xacro_file])

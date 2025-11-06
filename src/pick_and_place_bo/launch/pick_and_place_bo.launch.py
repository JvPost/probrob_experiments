from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder

def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("moveit_resources_panda").to_dict()

    return LaunchDescription([
        Node(
            package="mtc_task1",
            executable="mtc_task1_node",
            name="mtc_task1_node",
            output="screen",
            parameters=[moveit_config],
        )
    ])

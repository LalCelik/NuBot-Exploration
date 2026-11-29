"""Explore the environment by sending random navigation goals."""

import sys
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from rclpy.executors import ExternalShutdownException
from nav2_msgs.action import NavigateToPose
from nav_msgs.msg import OccupancyGrid

import numpy as np


class Explore(Node):

    def __init__(self):
        """Initialize the node, action client, and map subscriber."""
        super().__init__('explore')
        self.map = None
        self.map_dimensions = ()

        self.action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')

        # nav_msgs/OccupancyGrid.msg
        self.create_subscription(OccupancyGrid, 'map', self.map_callback, 10)


    def send_goal(self):
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = 0.0
        goal_msg.pose.pose.position.y = 0.0
        goal_msg.pose.pose.orientation.w = 1.0

        self.action_client.wait_for_server()
        future = self.action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)
        return future

    def feedback_callback(self, feedback_msg):
        self.get_logger().info(f'Received feedback: {feedback_msg.feedback}')


def main(args=None):
    """Initialize and run the explore node."""
    try:
        with rclpy.init(args=args):
            node = Explore()
            rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main(sys.argv)
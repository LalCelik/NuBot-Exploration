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
        self.map_dimensions = () #The unit is in # of cells
        self.sent_goal = False
        self.action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        self._future = None

        # nav_msgs/OccupancyGrid.msg
        self.create_subscription(OccupancyGrid, 'map', self.map_callback, 10)

    def get_rand_pose(self):
        x_origin = self.map.info.origin.position.x 
        y_origin = self.map.info.origin.position.y 
        col = np.random.randint(self.map_dimensions[0]) * self.map.info.resolution 
        row = np.random.randint(self.map_dimensions[1]) * self.map.info.resolution 
        x = x_origin + col
        y = y_origin + row 
        return (float(x),float(y))

    def map_callback(self, msg):
        self.map = msg
        self.map_dimensions = (msg.info.width, msg.info.height)

        if(self.sent_goal is False):
            self.sent_goal = True
            self._future = self.send_goal()
            
    def repeat_callback(self, future):
        result = future.result()

        if(result.accepted):
            # When the goal is accepted -> when the result arrives -> add callback
            result.get_result_async().add_done_callback(self.goal_reached)
        else:
            self.send_goal()

    def goal_reached(self, future):
        self.send_goal()

    def send_goal(self):
        x,y = self.get_rand_pose()
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.orientation.w = 1.0

        self.action_client.wait_for_server()
        future = self.action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)
        future.add_done_callback(self.repeat_callback)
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
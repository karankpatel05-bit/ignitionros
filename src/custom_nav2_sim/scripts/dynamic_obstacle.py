#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class MoveDynamicObstacles(Node):
    def __init__(self):
        super().__init__('move_dynamic_obstacles')
        self.pub1 = self.create_publisher(Twist, '/model/dynamic_obstacle_1/cmd_vel', 10)
        self.pub2 = self.create_publisher(Twist, '/model/dynamic_obstacle_2/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.t = 0.0

    def timer_callback(self):
        # Obstacle 1: Moves back and forth horizontally
        msg1 = Twist()
        msg1.linear.x = 2.0 * math.cos(self.t * 0.8)
        self.pub1.publish(msg1)

        # Obstacle 2: Moves back and forth vertically
        msg2 = Twist()
        msg2.linear.y = 1.5 * math.sin(self.t * 0.6)
        self.pub2.publish(msg2)

        self.t += 0.1

def main(args=None):
    rclpy.init(args=args)
    node = MoveDynamicObstacles()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

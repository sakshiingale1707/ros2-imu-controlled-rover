import math

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Twist


class ImuToCmd(Node):

    def __init__(self):
        super().__init__('imu_to_cmd')

        self.subscription = self.create_subscription(
            Imu,
            '/imu/data_raw',
            self.imu_callback,
            10
        )

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.get_logger().info(
            'IMU controller started: tilt the MPU6050 to control the rover'
        )

    def imu_callback(self, msg):

        # Read accelerometer data
        ax = msg.linear_acceleration.x
        ay = msg.linear_acceleration.y
        az = msg.linear_acceleration.z

        # Calculate roll and pitch
        roll = math.atan2(ay, az)

        pitch = math.atan2(
            -ax,
            math.sqrt(ay * ay + az * az)
        )

        roll_deg = math.degrees(roll)
        pitch_deg = math.degrees(pitch)

        # Initialize velocity command
        cmd = Twist()

        # Forward and reverse control
        pitch_abs = abs(pitch_deg)

        if pitch_abs < 8.0:
            cmd.linear.x = 0.0

        elif pitch_abs < 15.0:
            speed = 0.15
            cmd.linear.x = speed if pitch_deg > 0 else -speed

        elif pitch_abs < 25.0:
            speed = 0.30
            cmd.linear.x = speed if pitch_deg > 0 else -speed

        else:
            speed = 0.50
            cmd.linear.x = speed if pitch_deg > 0 else -speed

        # Left and right turning control
        if abs(roll_deg) < 8.0:
            cmd.angular.z = 0.0
        else:
            cmd.angular.z = max(
                -1.8,
                min(1.8, -0.08 * roll_deg)
            )

        # Publish velocity command
        self.publisher.publish(cmd)


def main(args=None):

    rclpy.init(args=args)
    node = ImuToCmd()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        # Stop rover when controller exits
        stop_cmd = Twist()
        node.publisher.publish(stop_cmd)

        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

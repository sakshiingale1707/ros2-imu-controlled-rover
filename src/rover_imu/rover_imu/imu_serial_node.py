import rclpy
import serial

from rclpy.node import Node
from sensor_msgs.msg import Imu


class ImuSerialNode(Node):

    def __init__(self):
        super().__init__('imu_serial_node')

        self.port = '/dev/ttyUSB0'
        self.baud = 115200

        try:
            self.ser = serial.Serial(
                self.port,
                self.baud,
                timeout=0.1
            )

            self.get_logger().info(
                f'Connected to Arduino on {self.port}'
            )

        except serial.SerialException as e:
            self.get_logger().error(
                f'Could not open {self.port}: {e}'
            )
            raise

        self.publisher = self.create_publisher(
            Imu,
            '/imu/data_raw',
            10
        )

        self.timer = self.create_timer(
            0.01,
            self.read_serial
        )

    def read_serial(self):

        try:

            line = self.ser.readline().decode(
                'utf-8',
                errors='ignore'
            ).strip()

            if not line:
                return

            # Ignore CSV header
            if line.startswith('AX'):
                return

            values = line.split(',')

            if len(values) != 6:
                return

            ax, ay, az, gx, gy, gz = map(float, values)

            msg = Imu()

            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = 'imu_link'

            # Accelerometer
            msg.linear_acceleration.x = ax
            msg.linear_acceleration.y = ay
            msg.linear_acceleration.z = az

            # Gyroscope
            msg.angular_velocity.x = gx
            msg.angular_velocity.y = gy
            msg.angular_velocity.z = gz

            # Orientation is not being calculated yet
            msg.orientation_covariance[0] = -1.0

            self.publisher.publish(msg)

        except ValueError:
            pass

        except serial.SerialException as e:
            self.get_logger().error(
                f'Serial error: {e}'
            )


def main(args=None):

    rclpy.init(args=args)

    node = ImuSerialNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

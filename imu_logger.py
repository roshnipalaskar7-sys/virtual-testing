import csv
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu

TOPIC = "/world/iris_rescue_maze/model/iris_with_gimbal/model/iris_with_standoffs/link/imu_link/sensor/imu_sensor/imu"

class ImuLogger(Node):
    def __init__(self):
        super().__init__("imu_logger")

        self.file = open("imu_data.csv", "w", newline="")
        self.writer = csv.writer(self.file)

        self.writer.writerow([
            "timestamp",
            "gyro_x", "gyro_y", "gyro_z",
            "accel_x", "accel_y", "accel_z",
            "qx", "qy", "qz", "qw"
        ])

        self.count = 0

        self.sub = self.create_subscription(
            Imu, TOPIC, self.callback, 100
        )

    def callback(self, msg):
        t = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

        self.writer.writerow([
            t,
            msg.angular_velocity.x,
            msg.angular_velocity.y,
            msg.angular_velocity.z,
            msg.linear_acceleration.x,
            msg.linear_acceleration.y,
            msg.linear_acceleration.z,
            msg.orientation.x,
            msg.orientation.y,
            msg.orientation.z,
            msg.orientation.w
        ])

        self.count += 1

        if self.count % 500 == 0:
            self.file.flush()
            self.get_logger().info(f"Recorded {self.count} IMU samples")

    def destroy_node(self):
        self.file.close()
        super().destroy_node()


rclpy.init()
node = ImuLogger()

try:
    rclpy.spin(node)
except KeyboardInterrupt:
    pass
finally:
    node.destroy_node()
    rclpy.shutdown()

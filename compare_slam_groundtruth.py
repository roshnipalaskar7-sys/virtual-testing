import threading
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from gz.transport13 import Node as GzNode
from gz.msgs10.pose_v_pb2 import Pose_V


class PoseComparison(Node):
    def __init__(self):
        super().__init__('slam_groundtruth_comparison')
        self.lock = threading.Lock()
        self.slam_pose = None
        self.gz_pose = None

        self.create_subscription(
            PoseStamped, '/camera_pose', self.slam_callback, 10
        )

        self.gz_node = GzNode()
        self.gz_node.subscribe(
            Pose_V,
            '/world/iris_rescue_maze/pose/info',
            self.gz_callback
        )

        self.create_timer(1.0, self.compare)
        self.get_logger().info('Ground-truth comparison started.')

    def slam_callback(self, msg):
        with self.lock:
            p = msg.pose.position
            self.slam_pose = (p.x, p.y, p.z)

    def gz_callback(self, msg):
        for pose in msg.pose:
            if pose.name == 'iris_with_gimbal':
                with self.lock:
                    p = pose.position
                    self.gz_pose = (p.x, p.y, p.z)
                return

    def compare(self):
        with self.lock:
            slam, truth = self.slam_pose, self.gz_pose

        if slam is None or truth is None:
            self.get_logger().info(
                f'Waiting: SLAM={slam is not None}, Gazebo={truth is not None}'
            )
            return

        dx = slam[0] - truth[0]
        dy = slam[1] - truth[1]
        dz = slam[2] - truth[2]
        error = (dx*dx + dy*dy + dz*dz) ** 0.5

        self.get_logger().info(
            f'SLAM={slam} | Gazebo={truth} | Raw difference={error:.3f} m'
        )


def main():
    rclpy.init()
    node = PoseComparison()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

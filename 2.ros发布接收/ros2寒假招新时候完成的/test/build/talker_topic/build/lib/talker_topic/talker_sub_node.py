import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class TalkerSubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        # 创建订阅者
        self.talker_subscriber_ = self.create_subscription(
            String, 'number', self.talker_callback, 10)

    def talker_callback(self, msg):
        # 在屏幕上输出订阅到的内容
        self.get_logger().info(f'listener: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = TalkerSubNode("talker_sub")  # 创建节点
    rclpy.spin(node)  # 保持节点运行
    rclpy.shutdown()

if __name__ == '__main__':
    main()
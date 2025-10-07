import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class TalkerPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        #创建话题发布者发布数字
        self.talker_publisher_ = self.create_publisher(String, 'number', 10)
        self.timer_ = self.create_timer(1, self.timer_callback)  #每秒发布一次

    def timer_callback(self):
        msg = String()  #实例化
        msg.data = '2024114546'  #内容为 '2024114546'
        self.talker_publisher_.publish(msg)  #发布
        self.get_logger().info(f'talker：{msg.data}')

def main():
    rclpy.init()
    node = TalkerPubNode('talker_pub')
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
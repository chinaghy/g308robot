# 导入必要的ROS库
import rospy
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D

# 定义全局变量来存储起始点的坐标
start_pose = None

# 回调函数，用于接收机器人的当前位置
def current_pose_callback(msg):
    global start_pose
    
    # 如果起始点尚未设置，则将当前位置设置为起始点
    if start_pose is None:
        start_pose = msg
        rospy.loginfo("起始点已设置: x=%f, y=%f", start_pose.x, start_pose.y)
    
    # 计算相对于起始点的相对坐标
    relative_pose = Pose2D()
    relative_pose.x = msg.x - start_pose.x
    relative_pose.y = msg.y - start_pose.y
    relative_pose.theta = msg.theta - start_pose.theta
    
    # 发布相对坐标
    relative_pose_pub.publish(relative_pose)
    rospy.loginfo("相对坐标: x=%f, y=%f, theta=%f", relative_pose.x, relative_pose.y, relative_pose.theta)

# 初始化ROS节点
rospy.init_node('publisher')

# 创建一个发布者，用于发布相对坐标
relative_pose_pub = rospy.Publisher('/relative_pose', Pose2D, queue_size=10)

# 创建一个订阅者，用于接收机器人的当前位置
rospy.Subscriber('/current_pose', Pose2D, current_pose_callback)

# 保持节点运行
rospy.spin()
#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def talker():
    rospy.init_node('student_id_publisher', anonymous=True)

    # 创建一个Publisher，发布到id话题
    pub = rospy.Publisher('id', String, queue_size=10)

    rate = rospy.Rate(1)  # 1 Hz
    id = "2024114546"

    while not rospy.is_shutdown():
        msg = "My student ID is: %s" % id
        rospy.loginfo(msg)
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
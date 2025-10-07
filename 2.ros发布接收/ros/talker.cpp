#include <ros/ros.h>
#include <std_msgs/String.h>
#include <sstream>

int main(int argc, char **argv)
{
    ros::init(argc, argv, "publisher");
    ros::NodeHandle n;

    ros::Publisher pub = n.advertise<std_msgs::String>("id", 10);
    ros::Rate loop_rate(1);

    std::string id = "2024114546";

    while (ros::ok())
    {
        std_msgs::String msg;
        std::stringstream ss;
        ss << "My student ID is: " << id;
        msg.data = ss.str();

        ROS_INFO("%s", msg.data.c_str());
        pub.publish(msg);

        ros::spinOnce();
        loop_rate.sleep();
    }
    return 0;
}

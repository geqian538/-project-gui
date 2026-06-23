#!/usr/bin/env python3
# ROS2 Python入口声明
import rclpy
from rclpy.node import Node
# 海龟速度消息
from geometry_msgs.msg import Twist
import math
import time

# 自定义绘图节点类，继承rclpy.Node
class DrawStarNode(Node):
    def __init__(self):
        # 节点命名：draw_star_node
        super().__init__("draw_star_node")
        # 创建发布者：话题 /turtle1/cmd_vel，消息Twist，队列10
        self.pub_vel = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        # 打印日志
        self.get_logger().info("ROS2 五角星绘图节点启动！")
        # 运动参数（可自由调整）
        self.linear_vel = 1.0          # 前进速度
        self.turn_deg = 144            # 五角星每次右转144°（固定几何值）
        self.move_sec = 2.0            # 每条边直行时间
        self.turn_sec = 1.5            # 转弯耗时
        self.turn_rad = math.radians(self.turn_deg) # 角度转弧度

    # 封装发布速度指令函数
    def send_vel(self, linear_x, angular_z, duration):
        twist = Twist()
        twist.linear.x = linear_x
        twist.angular.z = angular_z
        # 持续发送指定时长
        start = time.time()
        while time.time() - start < duration:
            self.pub_vel.publish(twist)
            rclpy.spin_once(self, timeout_sec=0.01)
        # 停止运动
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.pub_vel.publish(twist)

    # 绘图主逻辑
    def draw_pentagram(self):
        # 循环5次，绘制5条边
        for i in range(5):
            self.get_logger().info(f"绘制第{i+1}条边")
            # 1. 直线前进
            self.send_vel(self.linear_vel, 0.0, self.move_sec)
            # 2. 右转144度
            self.send_vel(0.0, self.turn_rad, self.turn_sec)
        self.get_logger().info("五角星绘制完成！")

def main(args=None):
    # 初始化ROS2 Python客户端
    rclpy.init(args=args)
    # 实例化节点
    star_node = DrawStarNode()
    # 执行绘图逻辑
    star_node.draw_pentagram()
    # 销毁节点、释放资源
    star_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

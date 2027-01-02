import rclpy 
import numpy as np
from rclpy.node import Node 
from std_msgs.msg import Float32

TIMER_PERIOD = 0.1

class SetPointPublisher(Node): 
    def __init__(self): 
        super().__init__('set_point_node')

        '''signal variables'''
        self.amplitude = 2.0
        self.omega = 1.0

        '''decalaring message data type'''
        self.signal_msg = Float32()

        '''getting current start time'''
        self.start_time = self.get_clock().now()

        '''declaring publisher and timer'''
        self.signal_publisher = self.create_publisher(Float32, 'motor_input_u', 10)
        self.timer = self.create_timer(TIMER_PERIOD, self.timer_cb)

        self.get_logger().info("SetPoint Node Started \U0001F680")

    def timer_cb(self):
        '''calculating elapsed time''' 
        elapsed_time = (self.get_clock().now() - self.start_time).nanoseconds/1e9

        '''setting msg data and pubslihing'''
        self.signal_msg.data = self.amplitude + np.sin(self.omega * elapsed_time)
        self.signal_publisher.publish(self.signal_msg)

def main(args = None): 
    rclpy.init(args=args)

    set_point = SetPointPublisher()

    try: 
        rclpy.spin(set_point)
    except KeyboardInterrupt: 
        pass 
    finally: 
        set_point.destroy_node()
        rclpy.try_shutdown()

if __name__=='__main__': 
    main()
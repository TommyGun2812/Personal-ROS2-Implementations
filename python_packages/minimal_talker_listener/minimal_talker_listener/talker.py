import rclpy
from rclpy.node import Node
from std_msgs.msg import String

TIMER_PERIOD = 0.5 #seconds
QOS = 10

class MinimalPublisher(Node): 
    def __init__(self):
        super().__init__('talker node')
        '''defining publisher and timer'''
        self.publisher = self.create_publisher(String, 'chatter', QOS)
        self.timer = self.create_timer(TIMER_PERIOD, self.timer_cb)
        '''just a little counter'''
        self.i = 0

    def timer_cb(self):
        '''defining ROS message type and content'''
        msg = String()
        msg.data = f"Hello World: {self.i}"
        '''publishing message'''
        self.publisher.publish(msg)
        self.get_logger().info(f"Publishing: {msg.data}") #ROS native shell printing
        self.i += 1 #updating counter

def main(args=None): 
    '''main function to execute'''
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()

    try: 
        rclpy.spin(minimal_publisher)
    except KeyboardInterrupt: 
        pass 
    finally: 
        if rclpy.ok(): 
            rclpy.shutdown()
        minimal_publisher.destroy_node()

if __name__=='__main__': 
    main()
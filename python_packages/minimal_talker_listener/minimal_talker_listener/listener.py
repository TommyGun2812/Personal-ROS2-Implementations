import rclpy 
from rclpy.node import Node 
from std_msgs.msg import String

TIMER_PERIOD = 0.5 #seconds
QOS = 10

class MinimalListener(Node):
    def __init__(self): 
        super().__init__('listener node')
        '''defining subscriber'''
        self.subscriber = self.create_subscription(
            String, 'chatter', self.listener_cb)

    def listener_cb(self, msg): 
        self.get_logger().info(f"I heard: {msg.data}")

def main(args=None): 
    '''main function to execute'''
    rclpy.init(args=args)
    minimal_subscriber = MinimalListener()

    try: 
        rclpy.spin(minimal_subscriber)
    except KeyboardInterrupt: 
        pass 
    finally: 
        if rclpy.ok(): 
            rclpy.shutdown()
        minimal_subscriber.destroy_node()

if __name__=='__main__': 
    main()    

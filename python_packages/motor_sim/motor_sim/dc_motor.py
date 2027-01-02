import rclpy 
from rclpy.node import Node 
from std_msgs.msg import Float32

class DCMotor(Node): 
    def __init__(self):
        super().__init__('dc_motor')

        '''system varaibles'''
        self.sample_time = 0.02
        self.param_K = 1.75
        self.param_T = 0.5
        self.initial_conditions = 0.0

        '''message type declaration'''
        self.motor_output_msg = Float32()

        self.input_u = 0.0
        self.output_y = self.initial_conditions

        '''subscriber decalartion'''
        self.motor_input_sub = self.create_subscription(
            Float32, 'motor_input_u', self.input_cb, 10)

        '''pubslisher and timer decalration'''
        self.motor_speed_pub = self.create_publisher(Float32, 'motor_speed_y', 10)
        self.timer = self.create_timer(self.sample_time, self.timer_cb)

        self.get_logger().info('Dynamical System Node Started \U0001F680')  

    def timer_cb(self): 
        '''DC Motor Equation 𝑦[𝑘+1] = 𝑦[𝑘] + ((−1/𝜏) 𝑦[𝑘] + (𝐾/𝜏) 𝑢[𝑘])'''
        self.output_y += (-1.0/self.param_T * self.output_y + self.param_K/self.param_T * self.input_u) * self.sample_time

        '''setting data and publishing message'''
        self.motor_output_msg.data = self.output_y
        self.motor_speed_pub.publish(self.motor_output_msg)

    def input_cb(self, input_sgn): 
        '''reading data from subscription'''
        self.input_u = input_sgn.data

def main(args=None): 
    rclpy.init(args=args)

    node = DCMotor()

    try: 
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass 
    finally: 
        node.destroy_node()
        rclpy.try_shutdown()

if __name__=="__main__": 
    main()

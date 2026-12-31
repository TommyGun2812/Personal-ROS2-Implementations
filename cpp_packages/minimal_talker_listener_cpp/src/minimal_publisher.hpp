class MinimalPublisher : public rclcpp::Node
{
    private: 
        rclcpp::TimerBase::SharedPtr timer_; 
        rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
        size_t count_;

        void timer_cb();

    public: 
        MinimalPublisher();
};
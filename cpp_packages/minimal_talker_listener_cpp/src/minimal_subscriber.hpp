class MinimalSubscriber : public rclcpp::Node
{
    private: 
        rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;

        void listener_cb(const std_msgs::msg::String &msg) const;
    public:
        MinimalSubscriber();

};

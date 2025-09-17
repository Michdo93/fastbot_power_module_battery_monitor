import board
import busio
import rclpy

from rclpy.node import Node
from sensor_msgs.msg import BatteryState
from std_msgs.msg import Header
from rcl_interfaces.msg import ParameterDescriptor

from adafruit_ads1x15.ads1115 import ADS1115
from adafruit_ads1x15.analog_in import AnalogIn

from fastbot_power_module_battery_monitor.power_module import voltage_input, voltage_to_current
from fastbot_power_module_battery_monitor.lipo_battery import lipo_3s_voltage_to_percentage

class BatteryMonitor(Node):
    def __init__(self):
        super().__init__('battery_monitor')

        i2c = busio.I2C(board.SCL, board.SDA)
        ads = ADS1115(i2c)
        
        self.channel_0_output_voltage = AnalogIn(ads, 0)
        self.channel_1_output_current = AnalogIn(ads, 1)
        self.channel_2_a_battery_voltage = AnalogIn(ads, 2)
        self.channel_3_b_battery_voltage = AnalogIn(ads, 3)
        
        self.declare_parameter(
            'capacity_ah',
            descriptor=ParameterDescriptor(dynamic_typing=True)
        )

        self.declare_parameter(
            'resistor_values.channel_0',
            descriptor=ParameterDescriptor(dynamic_typing=True)
        )

        self.declare_parameter(
            'resistor_values.channel_2',
            descriptor=ParameterDescriptor(dynamic_typing=True)
        )

        self.declare_parameter(
            'resistor_values.channel_3',
            descriptor=ParameterDescriptor(dynamic_typing=True)
        )

        self.capacity_ah = self.get_parameter('capacity_ah').get_parameter_value().double_value
        self.resistor_0 = self.get_parameter('resistor_values.channel_0').get_parameter_value().double_array_value
        self.resistor_1 = self.get_parameter('resistor_values.channel_2').get_parameter_value().double_array_value
        self.resistor_2 = self.get_parameter('resistor_values.channel_3').get_parameter_value().double_array_value
        
        self.active_battery_publisher = self.create_publisher(BatteryState, 
                                                              '/fastbot_1/battery_status', 10)
        
        self.a_battery_publisher = self.create_publisher(BatteryState, 
                                                              '/fastbot_1/battery_status/battery_a', 10)
        
        self.b_battery_publisher = self.create_publisher(BatteryState, 
                                                              '/fastbot_1/battery_status/battery_b', 10)
        
        self.timer = self.create_timer(1.0, self.publish_battery_states)

    def publish_battery_states(self) -> None:
        
        active_battery_msg = self.get_battery_status_message(
            'battery_active',
            self.capacity_ah,
            voltage_input(self.channel_0_output_voltage.voltage, *self.resistor_0),
            voltage_to_current(self.channel_1_output_current.voltage)
        )
        
        self.active_battery_publisher.publish(active_battery_msg)
        
        a_battery_msg = self.get_battery_status_message(
            'battery_a',
            self.capacity_ah,
            voltage_input(self.channel_2_a_battery_voltage.voltage, *self.resistor_1)
        )
        
        self.a_battery_publisher.publish(a_battery_msg)
        
        b_battery_msg = self.get_battery_status_message(
            'battery_b',
            self.capacity_ah,
            voltage_input(self.channel_3_b_battery_voltage.voltage, *self.resistor_2)
        )
        
        self.b_battery_publisher.publish(b_battery_msg)
        
    def get_battery_status_message(self, name: str, capacity_ah: float, battery_voltage: float, 
                                   battery_current: float = 0.0) -> BatteryState:
        
        msg = BatteryState()
        
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = name

        msg.voltage = battery_voltage
        msg.current = battery_current
        msg.capacity = capacity_ah
        msg.design_capacity = capacity_ah
        
        msg.percentage = lipo_3s_voltage_to_percentage(battery_voltage)

        msg.power_supply_status = BatteryState.POWER_SUPPLY_STATUS_DISCHARGING
        msg.power_supply_health = BatteryState.POWER_SUPPLY_HEALTH_GOOD
        msg.power_supply_technology = BatteryState.POWER_SUPPLY_TECHNOLOGY_LIPO
        
        msg.present = True

        cell_voltage = battery_voltage / 3.0
        msg.cell_voltage = [cell_voltage] * 3

        msg.location = name

        self.get_logger().info(
            f"Battery {name}: {msg.voltage:.2f}V | {msg.current:.2f}A | {msg.percentage * 100:.1f}%"
        )

        return msg

def main(args=None):
    rclpy.init(args=args)
    node = BatteryMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

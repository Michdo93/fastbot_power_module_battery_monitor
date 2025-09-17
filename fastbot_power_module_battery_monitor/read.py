import time
import board
import busio
from adafruit_ads1x15.ads1115 import ADS1115
from adafruit_ads1x15.analog_in import AnalogIn

from power_module import voltage_input, voltage_to_current

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS1115(i2c)

chan0 = AnalogIn(ads, 0)
chan1 = AnalogIn(ads, 1)
chan2 = AnalogIn(ads, 2)
chan3 = AnalogIn(ads, 3)

print('0: vbat_com\t1: consumption\t2: A input\t3: B input')

while True:
    # print(f'0: {chan0.voltage:.4f}V\t1: {chan1.voltage:.4f}V\t2: {chan2.voltage:.4f}V\t3: {chan3.voltage:.4f}V')
    # print(f'0: {chan0.value}\t1: {chan1.value}\t2: {chan2.value}\t3: {chan3.value}')

    # print(f'{voltage_input(chan3.voltage, 75.0, 25.1):.4f}V')

    print(chan1.voltage)
    print(f'{voltage_to_current(chan1.voltage):.4f}')

    time.sleep(1)

import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'fastbot_power_module_battery_monitor'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Robert Gruberski',
    maintainer_email='rgruberski@gmail.com',
    description='The FastBot robot power module battery monitor',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'battery_monitor = fastbot_power_module_battery_monitor.battery_monitor:main',
        ],
    },
)

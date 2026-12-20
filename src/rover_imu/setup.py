from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'rover_imu'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),

    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
        (
            os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')
        ),
    ],

    install_requires=['setuptools'],
    zip_safe=True,

    maintainer='sakshiingale',
    maintainer_email='sakshiingale170207@gmail.com',

    description='Arduino MPU6050 rover control',
    license='Apache-2.0',

    extras_require={
        'test': [
            'pytest',
        ],
    },

    entry_points={
        'console_scripts': [
            'imu_serial_node = rover_imu.imu_serial_node:main',
            'imu_to_cmd = rover_imu.imu_to_cmd:main',
        ],
    },
)

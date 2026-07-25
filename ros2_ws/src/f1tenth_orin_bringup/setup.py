from glob import glob
from setuptools import find_packages, setup


package_name = 'f1tenth_orin_bringup'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='pengliangtian06-commits',
    maintainer_email='pengliangtian@users.noreply.github.com',
    description='Humble bringup for an Orin Nano F1TENTH vehicle.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'lidar_safety_stop = f1tenth_orin_bringup.lidar_safety_stop:main',
        ],
    },
)

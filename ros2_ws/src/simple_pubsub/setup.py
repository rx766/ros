from setuptools import setup

package_name = 'simple_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='YourName',
    maintainer_email='youremail@example.com',
    description='Simple ROS2 Publisher and Subscriber example',
    license='MIT',
    entry_points={
        'console_scripts': [
            'temperature_publisher = simple_pubsub.temperature_publisher:main',
            'temperature_subscriber = simple_pubsub.temperature_subscriber:main',
        ],
    },
)

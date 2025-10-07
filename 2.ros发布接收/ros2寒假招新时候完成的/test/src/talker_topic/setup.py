from setuptools import setup

package_name = 'talker_topic'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='guihuayu',
    maintainer_email='guihuayu@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker_node = talker_topic.talker_pub_node:main',
            'listener_node = talker_topic.talker_sub_node:main',
        ],
    },
)

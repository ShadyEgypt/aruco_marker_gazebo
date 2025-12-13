from setuptools import find_packages, setup
import os

package_name = 'aruco_marker_gazebo'

def recursive_data_files(src_dir, dest_dir):
    data_files = []
    for root, _, files in os.walk(src_dir):
        install_path = os.path.join(
            dest_dir,
            os.path.relpath(root, src_dir)
        )
        file_paths = [os.path.join(root, f) for f in files]
        if file_paths:
            data_files.append((install_path, file_paths))
    return data_files


data_files = [
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
]

# Add models recursively
data_files += recursive_data_files('models', 'share/' + package_name + '/models')

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=data_files,
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shady',
    maintainer_email='shadyrafat60@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [],
    },
)

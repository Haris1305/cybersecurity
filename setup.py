from setuptools import find_packages, setup
from typing import List

def get_requirements() -> List[str]:
    with open('requirements.txt', 'r') as file:
        requirements = file.read().splitlines()
        for req in requirements:
            if req.startswith('-e .'):
                requirements.remove(req)
    return requirements

setup(
    name='cybersecurity-project',
    version='0.1.0',
    packages=find_packages(),
    install_requires=get_requirements(),
    description='A cybersecurity project for AI course',
    author='Haris Khan'
)
from setuptools import find_namespace_packages, setup
from typing import List


def get_requirements(file_path:str)->List[str]:
    '''
    this function will return the list of get_requirements
    '''
    requirements=[]

    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]


setup(
name = 'ML Project',
version='0.0.1',
author='Rajesh',
author_email='rajeshvalligatla78@gmail.com',
packages=find_namespace_packages(),
install_requires=get_requirements('requirement.txt'),

)
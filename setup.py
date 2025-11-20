# from setuptools import find_packages, setup
# setup(
#     name="Medical_ChatBot",
#     version="0.1.0",
#     author="Narendra Gurjar",
#     packages=find_packages(),
#     install_requires=[]
#     )
from setuptools import find_packages, setup
from typing import List

def get_requirements(file_path:str)->List[str]:
    '''
    this function will return the list of requirements
    '''
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]

        if "-e ." in requirements:
            requirements.remove("-e .")
    
    return requirements

setup(
    name="Medical_ChatBot",
    version="0.0.1",
    author="Narendra Gurjar",
    author_email="teenie0109@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)
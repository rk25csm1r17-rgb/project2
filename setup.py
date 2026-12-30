from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = "-e ."


def get_requirements(file_path: str) -> List[str]:
    """Read and validate package requirements from a requirements file."""
    requirements: List[str] = []

    with open(file_path, encoding="utf-8") as file:
        for line in file:
            requirement = line.strip()
            if (
                requirement
                and not requirement.startswith("#")
                and requirement != HYPHEN_E_DOT
            ):
                requirements.append(requirement)

    return requirements

setup(
    name='mlproject',
    version='0.0.1',
    author="ravi",
    author_email='rk25cm1r17@student.nitw.ac.in',
    packages=find_packages(),
    install_requires=get_requirements('requirments.txt')
)
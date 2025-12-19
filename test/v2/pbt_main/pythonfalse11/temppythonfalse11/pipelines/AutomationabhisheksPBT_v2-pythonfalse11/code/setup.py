from setuptools import setup, find_packages

setup(
    name='AutomationabhisheksPBT_v2-pythonfalse11',
    version='1.0',
    packages=find_packages(include=['automationabhishekspbt_v2pythonfalse11*']),
    description='AutomationabhisheksPBT_v2-pythonfalse11',
    install_requires=[
        'prophecy-libs==2.1.8'
    ],
    entry_points={
        'console_scripts': [
            'main = automationabhishekspbt_v2pythonfalse11.pipeline:main',
        ],
    },
    data_files=[(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require={
        'test': ['pytest', 'pytest-html'],
    }
)
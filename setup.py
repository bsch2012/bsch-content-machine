from setuptools import setup, find_packages

setup(
    name="bsch-content-machine",
    version="0.1.0",
    author="Basko Schnyder",
    description="AI content generation framework for Southeast Asian creators",
    url="https://github.com/bsch2012/bsch-content-machine",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "anthropic>=0.18.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
    ],
)

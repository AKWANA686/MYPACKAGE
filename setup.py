from setuptools import setup, find_packages

setup(
    name="MYPACKAGE",
    version="0.1",
    packages=find_packages(exclude=["tests*"]),
    license="MIT",
    description="A package that provides a function to return the top n items in an array.",
    long_description=open("README.md").read(),
    install_requires=["numpy"],
    url="https://github.com/AKWANA686/MYPACKAGE",
    author="AKWANA",
    author_email="akwanaoliver@gmail.com",
)

from setuptools import setup, find_packages

setup(
    name="mlops_project1",
    version="0.0.1",
    description="An MLOps project for productionizing models",
    author="Vikash Das",
    author_email="vikashdas770@gmail.com",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        # put your dependencies here, or leave empty for now
    ],
)


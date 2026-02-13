from setuptools import setup, find_packages

setup(
    name="infinite-runner",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pydantic>=2.0.0",
        "python-dotenv>=1.0.0",
        "click>=8.1.7",
        "rich>=13.5.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-mock>=3.11.1",
            "black>=23.7.0",
            "ruff>=0.0.287",
            "mypy>=1.5.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "infinite-runner=infinite_runner.standalone.cli:main",
        ],
    },
    python_requires=">=3.8",
)

from setuptools import setup, find_packages

setup(
    name="ai-devtools-cli",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "rich>=13.0.0",
        "click>=8.0.0",
        "pydantic>=2.0.0",
        "pytest>=7.0.0",
        "pytest-cov>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "ai-config=cli.resilience_wrapper:main",
            "ai-config-core=cli.auto_configurador:main",
        ],
    },
    python_requires=">=3.10",
)

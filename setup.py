
from setuptools import setup, find_packages

setup(
    name="mcq-test-with-llm",
    version="1.0.0",
    description="MCQ Test Generator using Gemini LLM",
    author="Anjali Uppu",
    packages=find_packages(),
    install_requires=[
        "google-generativeai",
        "pydantic",
        "ipywidgets"
    ],
    python_requires=">=3.9",
)

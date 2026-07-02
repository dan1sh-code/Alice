from setuptools import setup, find_packages

setup(
    name="alice-ai",
    version="1.0.0",
    description="Alice - An Intelligent AI Assistant Framework",
    author="Dan1sh Code",
    packages=find_packages(),
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "torch==2.1.0",
        "transformers==4.35.0",
        "spacy==3.7.2",
        "gtts==2.4.0",
        "pydantic==2.5.0",
        "python-dotenv==1.0.0",
        "sqlalchemy==2.0.23",
        "SpeechRecognition==3.10.0",
    ],
    python_requires=">=3.9",
)
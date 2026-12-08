# Intro to Transformers

This is a small first project using a pre-trained language model. It uses
Hugging Face Transformers to load GPT-2 and generate text from a prompt.

## Requirements

- Python 3
- A working internet connection the first time you run the script (to download
  the model files)

## Setup

From this project folder, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

```bash
python intro_transformers.py
```

The script generates text starting with the prompt in `intro_transformers.py`.
The generated text may vary between runs. GPT-2 is a pre-trained model; this
project uses it for text generation and does not train a model.

## Hugging Face downloads

The model is downloaded from the Hugging Face Hub the first time the script
runs. A Hugging Face token is not required for this public model. You may see
a warning about unauthenticated requests; that is informational, and the
download can still succeed.

## Output

Here is the terminal output from running the script:

![Terminal output showing GPT-2 text generation](image.png)

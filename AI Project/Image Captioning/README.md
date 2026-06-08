# Image Captioning AI

## Description

Image Captioning AI is a Python-based project that automatically generates captions for images using a pre-trained AI model. It combines Computer Vision and Natural Language Processing (NLP) to understand image content and produce meaningful text descriptions.

## Features

* Generate captions for images automatically
* Uses pre-trained Vision Transformer (ViT) and GPT-2 models
* Simple and beginner-friendly implementation
* Built with Python and Hugging Face Transformers

## Technologies Used

* Python
* PyTorch
* Hugging Face Transformers
* Pillow (PIL)

## Installation

```bash
pip install transformers torch pillow
```

```bash
python main.py
```

## Example Output

```text
Caption: a man in a red shirt is standing in front of a wall 
```

## How It Works

```text
Image → Vision Transformer (ViT) → Feature Extraction
      → GPT-2 → Caption Generation → Output
```


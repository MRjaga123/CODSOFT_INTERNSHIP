from transformers import VisionEncoderDecoderModel
from transformers import ViTImageProcessor
from transformers import AutoTokenizer
from PIL import Image
import torch

# Load pre-trained model
model = VisionEncoderDecoderModel.from_pretrained(
    "nlpconnect/vit-gpt2-image-captioning"
)

feature_extractor = ViTImageProcessor.from_pretrained(
    "nlpconnect/vit-gpt2-image-captioning"
)

tokenizer = AutoTokenizer.from_pretrained(
    "nlpconnect/vit-gpt2-image-captioning"
)

# Load image
image_path = "jagadeesh.jpg"
image = Image.open(image_path)

if image.mode != "RGB":
    image = image.convert("RGB")

# Convert image to model input
pixel_values = feature_extractor(
    images=image,
    return_tensors="pt"
).pixel_values

# Generate caption
output_ids = model.generate(
    pixel_values,
    max_length=30,
    num_beams=4
)

# Decode caption
caption = tokenizer.decode(
    output_ids[0],
    skip_special_tokens=True
)

print("Caption:", caption)
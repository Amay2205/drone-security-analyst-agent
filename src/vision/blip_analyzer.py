

import json
from pathlib import Path

import torch
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration


# Select CPU because CUDA is not available
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load pretrained BLIP model
model_name = "Salesforce/blip-image-captioning-base"

print("Loading BLIP model...")

processor = BlipProcessor.from_pretrained(model_name)
model = BlipForConditionalGeneration.from_pretrained(model_name)

model.to(device)
model.eval()

print(f"BLIP model loaded successfully on {device.upper()}")


def generate_caption(image_path):
    """Generate a natural-language caption for an image."""

    image = Image.open(image_path).convert("RGB")

    inputs = processor(
        images=image,
        return_tensors="pt"
    ).to(device)

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=50
        )

    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return caption




if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    frames_directory = project_root / "data" / "sample_frames"

    image_files = sorted(frames_directory.glob("*.jpg"))

    results = []

    print(f"\nFound {len(image_files)} frames")

    for image_path in image_files:

        print(f"\nAnalyzing: {image_path.name}")

        caption = generate_caption(image_path)

        print(f"Generated Caption: {caption}")

        results.append({
            "frame": image_path.name,
            "description": caption
        })

    output_path = project_root / "data" / "blip_captions.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"\nCaptions saved to: {output_path}")

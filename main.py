import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification
from PIL import Image
from pathlib import Path

# Load pretrained model
model_name = "google/vit-base-patch16-224"
processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForImageClassification.from_pretrained(model_name)

# Function to analyze a single image
# Function to analyze a single image
def analyze_image(image_path):
    img = Image.open(image_path).convert("RGB")
    inputs = processor(images=img, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        probs = torch.nn.functional.softmax(logits, dim=-1)
        top_probs, top_labels = torch.topk(probs, k=5)  # Top 5 predictions

    # Correct way to iterate over batch (only 1 image here)
    tags = [
        f"{model.config.id2label[label.item()]} ({prob.item():.2f})"
        for label, prob in zip(top_labels[0], top_probs[0])
    ]
    tags_str = ", ".join([t.split(" (")[0] for t in tags])  # Just tag names
    return f"{Path(image_path).name}: Top Tags -> {tags_str}"

# Process all images in samples folder
if __name__ == "__main__":
    sample_folder = Path("samples")
    for image_file in sample_folder.glob("*.*"):  # all image files
        result = analyze_image(image_file)
        print(result)

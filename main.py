
import torch
from torchvision import models
from torchvision.models import ResNet18_Weights
from PIL import Image

# Load pretrained ResNet18 model
weights = ResNet18_Weights.IMAGENET1K_V1
model = models.resnet18(weights=weights)
model.eval()

# Preprocess image
preprocess = weights.transforms()
img = Image.open("image.jpg").convert("RGB")
batch = preprocess(img).unsqueeze(0)

# Run prediction
with torch.no_grad():
    output = model(batch)

# Calculate probabilities
probs = torch.nn.functional.softmax(output[0], dim=0)

class_id = probs.argmax().item()
class_name = weights.meta["categories"][class_id]
confidence = probs[class_id].item()

print(f"Prediction: {class_name} ({confidence * 100:.2f}%)")

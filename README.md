# Image Recognition Using PyTorch and ResNet18

A simple image classification project built with **Python, PyTorch, and Torchvision**. This project uses a pretrained ResNet18 convolutional neural network (CNN) to identify objects in images using the ImageNet dataset.

## Features

- Uses pretrained ResNet18 (ImageNet).
- Automatically preprocesses input images.
- Predicts the most likely object category.
- Displays the predicted class and confidence score.
- Uses PyTorch inference mode for efficient prediction.

## Project Structure

```text
image_recognition/
│
├── main.py          # Main image classification script
├── image.jpg        # Input image
└── README.md        # Project documentation
```

## Requirements

- Python 3.13 (or a compatible Python version)
- PyTorch
- Torchvision
- Pillow
- Internet connection for the initial model download

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd image_recognition
```

### 2. Install dependencies

```bash
python3 -m pip install torch torchvision pillow
```

### 3. macOS SSL Certificate Setup

If Python encounters an SSL certificate verification error while downloading pretrained model weights, run:

```bash
open "/Applications/Python 3.13/Install Certificates.command"
```

This installs the required SSL certificates for your Python installation.

## Usage

1. Place the image you want to classify in the project directory.
2. Name the image `image.jpg`, or update the filename in `main.py`.
3. Run the program:

```bash
python3 main.py
```

On the first execution, PyTorch automatically downloads the pretrained ResNet18 weights.

## Example Output

```text
Prediction: golden retriever (98.45%)
```

*The prediction and confidence score depend on the input image.*

## How It Works

1. **Model Loading:** Loads pretrained ResNet18 weights trained on ImageNet.
2. **Image Preprocessing:** Resizes, crops, and normalizes the input image using the model's recommended transformations.
3. **Inference:** Passes the processed image through the neural network.
4. **Softmax:** Converts the model's raw output into class probabilities.
5. **Classification:** Selects the category with the highest probability.
6. **Confidence:** Displays the probability associated with the predicted category.

## Technologies Used

- Python
- PyTorch
- Torchvision
- ResNet18
- ImageNet
- Pillow (PIL)

## Model Information

| Property | Description |
|---|---|
| Architecture | ResNet18 |
| Pretrained Weights | ImageNet-1K V1 |
| Number of Classes | 1,000 |
| Framework | PyTorch |
| Task | Image Classification |

## Future Improvements

- Support multiple image formats.
- Display the top 5 predictions.
- Build a graphical user interface.
- Create a web application using Flask or FastAPI.
- Allow users to upload images directly.

## License

This project is intended for educational and personal learning purposes.

# ResNet18 from Scratch: CIFAR-10 Classifier

A ResNet18 model built from scratch in PyTorch, trained on CIFAR-10, and deployed as a web app using FastAPI.

> [!Note]  
> Since this model is trained only on the CIFAR-10 classes (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck), please test the web app with an image from one of these classes.

**Live demo:** https://resnet18-jl9e.onrender.com/

**Training notebook:** [Open in Colab](https://colab.research.google.com/drive/1ueKOTKMQuu2K2d7TKTGRBrNWgWyXR-XD?usp=sharing)

Demo:

![Aeroplane-demo](./assets/demo-aeroplane.gif)

## Objectives

- Understand how CNNs work under the hood and how they learn features and patterns.
- Learn how to train a model end to end.
- Understand how residual connections make it possible to train deep networks without the degradation problem or vanishing/exploding gradients.
- Learn how trained models are served to users in production.

## Results

**Final test accuracy: 95.03%** on CIFAR-10

![Training & testing metrics](./metrics/curves.png)

| Split | Accuracy | Loss   |
| ----- | -------- | ------ |
| Train | 99.94%   | 0.0033 |
| Test  | 95.03%   | 0.1848 |

Trained for 100 epochs (final-epoch results).

## Model and training details

**Model:** ResNet-18 implemented from scratch in PyTorch and trained from Kaiming Uniform initialization (no pretrained weights).

**Total number of parameters in model**: 11173962

**Dataset:** CIFAR-10 (50,000 training and 10,000 test images, 32×32 RGB, 10 classes).

**Preprocessing and Augmentation**

Training images were converted to tensors, scaled to [0, 1], cast to `float32`, and normalized with the per-channel mean and standard deviation of the CIFAR-10 training set (mean = 0.4914, 0.4822, 0.4465; std = 0.2470, 0.2435, 0.2616). Test images received the same conversion and normalization

Augmentation was applied to the training set only:

- Random crop (32×32 with 4-pixel padding), applied with probability 0.5
- Random horizontal flip, applied with probability 0.5

**Hyperparameters**

| Setting               | Value                                   |
| --------------------- | --------------------------------------- |
| Optimizer             | SGD (momentum 0.9)                      |
| Initial learning rate | 0.1                                     |
| Weight decay          | 5e-4                                    |
| LR schedule           | Cosine annealing (`T_max` = 100 epochs) |
| Loss function         | Cross-entropy                           |
| Batch size            | 128                                     |
| Epochs                | 100                                     |

**Hardware**

Training ran on a free-tier Google Colab T4 GPU. One epoch (training plus evaluation) took about 54 seconds.

## Run locally

**Prerequisite:** Python 3.14.2 (check with `python --version`).

1. Clone the repository and move into it:

```bash
git clone https://github.com/Swayam-Alhat/ResNet18.git
cd ResNet18
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

3. Install the dependencies (versions are pinned in `requirements.txt`):

```bash
pip install -r requirements.txt
```

4. Start the web app:

```bash
uvicorn main:app --reload
```

5. Open http://127.0.0.1:8000 in your browser and upload an image from one of the CIFAR-10 classes.

## Tech stack

- **Model and training:** Python, PyTorch (torchvision), trained on a Google Colab T4 GPU
- **Web app:** FastAPI & uvicorn backend with an HTML/CSS/JS frontend, deployed on Render

## Limitations

- **Limited to 10 classes:** The model is trained only on the CIFAR-10 classes (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck). Images of anything else (for example a human, goat, or tiger) are still forced into one of these 10 classes, so the prediction is not meaningful.

- **Mild overfitting:** The model reaches 99.94% train accuracy but 95.03% test accuracy, a gap of about 5 percentage points. Stronger data augmentation (for example Cutout or RandomErasing) or label smoothing could narrow it.

## Repository Structure

- `assets/`: Demo GIF file
- `intuition/`: Markdown notes on what I learned during development and deployment.
- `metrics/`: Training and testing curves.
- `model/`: ResNet18 architecture (`.py`), inference code (`.py`), and trained weights (`.pth`).
- `index.html`: Frontend.
- `main.py`: FastAPI app that handles requests and returns the predicted label.
- `requirements.txt`: Python dependencies with pinned versions.
- `.gitignore`: Files and folders ignored by Git.

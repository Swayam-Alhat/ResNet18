# ResNet18 from Scratch: CIFAR-10 Classifier

A ResNet18 model built from scratch in PyTorch, trained on CIFAR-10, and deployed as a web app using FastAPI.

**Live demo:** https://resnet18-jl9e.onrender.com/

**Training notebook:** [Open in Colab](https://colab.research.google.com/drive/1ueKOTKMQuu2K2d7TKTGRBrNWgWyXR-XD?usp=sharing)

<!-- ![Aeroplane-demo](./assets/demo-aeroplane.gif)
![Automobile-demo](./assets/demo-automobile.gif) -->

<table>
  <tr>
    <td align="center"><img src="./assets/demo-Automobile.gif" width="400" alt="Car classification demo"></td>
    <td align="center"><img src="./assets/demo-aeroplane.gif" width="400" alt="Aeroplane classification demo"></td>
  </tr>
  <tr>
    <td align="center"><sub>Car</sub></td>
    <td align="center"><sub>Aeroplane</sub></td>
  </tr>
</table>

## Objectives

- Understand how CNNs work under the hood and how they learn features and patterns.
- Learn how to train a model end to end.
- Understand how residual connections make it possible to train deep networks without the degradation problem or vanishing/exploding gradients.
- Learn how trained models are served to users in production.

## Results

**Final test accuracy: 95.03%** on CIFAR-10 after 100 epochs.

![Training & testing metrics](./metrics/curves.png)

| Split | Accuracy | Loss   |
| ----- | -------- | ------ |
| Train | 99.94%   | 0.0033 |
| Test  | 95.03%   | 0.1848 |

Trained for 100 epochs (final-epoch results).

## Repository Structure

- `intuition/`: Markdown notes on what I learned during development and deployment.
- `model/`: ResNet18 architecture (`.py`), inference code (`.py`), and trained weights (`.pth`).
- `metrics/`: Training and testing curves.
- `index.html`: Frontend.
- `main.py`: FastAPI app that handles requests and returns the predicted label.
- `requirements.txt`: Python dependencies with pinned versions.
- `.gitignore`: Files and folders ignored by Git.

> [!NOTE]
> Python version: 3.14.2

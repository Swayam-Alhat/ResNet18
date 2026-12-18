# ResNet18

I built ResNet18 model from scratch using pytorch and trained on cifar10 dataset. I deployed this model using FastAPI.

live link: https://resnet18-jl9e.onrender.com/

Model was built, trained, and tested in this Colab notebook:
[Open in Colab](https://colab.research.google.com/drive/1ueKOTKMQuu2K2d7TKTGRBrNWgWyXR-XD?usp=sharing)

Objectives of this project:

- To understand how CNNs works under the hood & how they learn features and patterns
- To understand how to train models
- To understand how Residual connections in architecture (CNN) helps to build and train deep neural nets without having degradation problem & vanishing/exploding gradient problem
- How trained models are served to users in production

structure of repo:

- `intuition`: This folder contains md files of notes and learning during development and deployment
- `model`: This folder contains files related to ResNet18 model. It has two python files of architecture & inference. And also contains trained parameters file i.e .pth file
- `.gitignore`: contains file or folder names that needs to be ignore by git
- `index.html`: HTML file of frontend
- `main.py`: FastAPI app file that contains python to process requests and return label
- `requirements.txt`: list of packages with versions

> [!Note]  
> Python version: 3.14.2

## ResNet18 metrics

![Training & Testing metrics](./metrics/curves.png)

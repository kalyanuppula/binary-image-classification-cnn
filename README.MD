<div align="center">

# 🐱 Cat vs. Dog Image Classification using CNN

**A deep learning project that classifies images of cats and dogs using a Convolutional Neural Network (CNN) built with TensorFlow and Keras.**

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TensorFlow-Keras-FF6F00?logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Deep_Learning-CNN-6A5ACD" alt="CNN">
  <img src="https://img.shields.io/badge/Task-Binary_Classification-2E8B57" alt="Binary classification">
</p>

</div>

---

## 📌 Overview

This project implements a **Convolutional Neural Network (CNN)** to distinguish between cat and dog images. It covers the core stages of an image-classification workflow, including image preprocessing, data augmentation, model construction, training, and prediction.

The project is intended to demonstrate practical understanding of CNN fundamentals and an end-to-end image classification pipeline.

## ✨ Key Features

- Image loading and preprocessing
- Image resizing to **64 × 64**
- Pixel normalization
- Data augmentation to help improve generalization
- CNN model built with TensorFlow/Keras
- Binary classification using a sigmoid output
- Prediction on new images

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Cat & Dog Image Dataset] --> B[Explore Dataset]
    B --> C[Resize Images to 64 × 64]
    C --> D[Normalize Pixel Values]
    D --> E[Apply Data Augmentation]
    E --> F[Build CNN Model]
    F --> G[Train Model]
    G --> H[Evaluate Model]
    H --> I[Predict: Cat or Dog]
```

## 🧠 CNN Architecture

The model uses a compact CNN architecture for binary image classification.

```mermaid
flowchart TD
    A["Input Image<br/>64 × 64 × 3"] --> B["Conv2D<br/>32 filters · 3 × 3 · ReLU"]
    B --> C["MaxPooling2D<br/>2 × 2"]
    C --> D["Flatten"]
    D --> E["Dense<br/>128 units · ReLU"]
    E --> F["Output Dense<br/>1 unit · Sigmoid"]
    F --> G["Prediction<br/>Cat or Dog"]
```

| Layer | Configuration | Purpose |
|---|---|---|
| Conv2D | 32 filters, 3 × 3, ReLU | Extract image features |
| MaxPooling2D | 2 × 2 | Reduce spatial dimensions |
| Flatten | — | Convert feature maps into a vector |
| Dense | 128 units, ReLU | Learn feature combinations |
| Output Dense | 1 unit, Sigmoid | Predict the binary class |

## 🖼️ Visual Results

Add your generated plots or sample prediction images to an `images/` folder in the repository, then uncomment or update the image paths below.

<!--
### Training Accuracy
![Training Accuracy](images/accuracy-plot.png)

### Training Loss
![Training Loss](images/loss-plot.png)

### Sample Predictions
![Sample Predictions](images/sample-predictions.png)
-->

> **Tip:** Screenshots and plots should be generated from your actual notebook/model results. Avoid adding illustrative images as if they were measured results.

## 🛠️ Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Data Processing:** NumPy
- **Visualization:** Matplotlib
- **Development:** Jupyter Notebook

## 📂 Repository Structure

```text
cnn-cat-vs-dog-image-classification/
├── images/                         # Plots and sample prediction visuals
├── notebooks/
│   └── cnn_cat_dog_classification.ipynb
├── README.md
└── requirements.txt
```

*Adjust the structure above to match the files actually present in your repository.*

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kalyanuppula/cnn-cat-vs-dog-image-classification.git
cd cnn-cat-vs-dog-image-classification
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare the dataset

Arrange the dataset according to the directory structure expected by your notebook and data loader. Update the dataset path in the notebook if required.

### 4. Run the notebook

Open the notebook in Jupyter Notebook or JupyterLab and execute the cells in order.

## 📈 Training Configuration

| Parameter | Value |
|---|---|
| Input image size | 64 × 64 |
| Convolution filters | 32 |
| Kernel size | 3 × 3 |
| Pooling size | 2 × 2 |
| Fully connected units | 128 |
| Output activation | Sigmoid |
| Optimizer | Adam |
| Loss function | Binary Crossentropy |
| Training epochs | 25 |

## 🎯 Learning Outcomes

- Understand the fundamentals of Convolutional Neural Networks
- Apply preprocessing and augmentation to image data
- Build and compile a CNN using TensorFlow/Keras
- Understand binary classification with a sigmoid output
- Train a model and make predictions on unseen images

## 🔮 Possible Improvements

- Experiment with deeper CNN architectures
- Compare model performance with transfer learning
- Tune image size, batch size, and hyperparameters
- Add model evaluation visualizations
- Create a simple interface for uploading and classifying images

## 👤 Author

**Uppula Kalyan**

- GitHub: [@kalyanuppula](https://github.com/kalyanuppula)

---

<div align="center">
  <sub>Built as a hands-on deep learning project to explore image classification with CNNs.</sub>
</div>

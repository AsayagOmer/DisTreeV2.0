# DisTree 🍊

**Detection of Common Orange Diseases Using Deep Learning**

## 📘 Overview

DisTree is a machine learning-based desktop application designed to help citrus farmers detect common orange diseases through image classification. The model classifies uploaded images of oranges as either healthy or diseased using a trained convolutional neural network (CNN). It operates locally to support usage in remote agricultural areas where internet access is limited.

## 🎯 Goals

* Help farmers identify orange diseases early and efficiently.
* Develop an accurate and lightweight model using transfer learning.
* Provide an intuitive, user-friendly local application for disease classification.

## 🧠 Model Architecture

The project uses **MobileNetV2** with **transfer learning** for its balance of accuracy and computational efficiency. The model was trained on over 5,900 labeled images and fine-tuned to recognize subtle differences between healthy oranges and those affected by diseases.

* **Model Type**: Convolutional Neural Network (CNN)
* **Framework**: TensorFlow / Keras
* **Input Size**: 224x224 RGB images
* **Output**: Disease prediction (classification)

## 📦 Dataset

Images were sourced from:

1. [Kaggle - Orange Diseases Dataset by Jonathan Cristovão](https://www.kaggle.com/)
2. A dataset from the American Farmers Association

* **Training Set**: \~4,800 images
* **Validation Set**: \~1,190 images

All images were resized and preprocessed using OpenCV.

**NOTE:** I have performed data augmentation.

## 💻 Local Application

The app was developed to be used without internet access, focusing on:

* Fast local predictions
* Simple and accessible GUI
* Minimal system requirements

### 🔑 Features

* Upload and classify orange images (JPG, JPEG, PNG)
* Simple UI with "Upload" and "Reset" buttons
* Displays prediction result directly below the image

## 🛠 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/DisTree.git
cd DisTree
```

### 2. Install Requirements

```bash
pip install -r requirements.txt
```

### 3. Launch the Application

```bash
python app.py
```

Make sure the pre-trained model file (`model.h5`) is located in the project directory.

## 🗃 File Structure

```
DisTree/
├── app.py              # Main application script
├── model.h5            # Pre-trained MobileNetV2 model
├── requirements.txt    # Python dependencies
├── utils/              # Image preprocessing and model loading
└── assets/             # Icons and interface visuals
```

## 🔒 Constraints

* Works offline only
* Accepts images in JPG, JPEG, or PNG formats
* Optimized for moderate-resolution input (224x224 pixels)

## 🙋‍♂️ Author

**Omer Asayag**
Senior Year Student, David Ben Gurion Six-Year High School
Project supervised by Galina Weislevai
Submission Date: 13/04/2023


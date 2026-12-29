# 🍎 Fruit Quality Classification Using Deep Learning

A deep learning project for classifying fruit quality from images using Convolutional Neural Networks (CNN) and transfer learning. This project compares four deep learning architectures: Custom CNN, MobileNetV2, ResNet50, and EfficientNetB0.

## 📌 Project Description

Fruit quality inspection is commonly performed manually, which can be time-consuming and may produce inconsistent results. This project aims to develop an image-based classification system that can identify fruit quality automatically using deep learning.

The project focuses on:
- Developing a Custom CNN model for image classification.
- Implementing transfer learning using MobileNetV2, ResNet50, and EfficientNetB0.
- Comparing model performance using evaluation metrics.
- Visualizing training performance and classification results.
- Providing a web application for image-based prediction.

## 🧠 Models

Four models were developed and evaluated:

| Model | Description |
|---|---|
| **Custom CNN** | A convolutional neural network designed and trained from scratch. |
| **MobileNetV2** | A lightweight pretrained CNN architecture designed for computational efficiency. |
| **ResNet50** | A 50-layer residual network that uses skip connections to support deeper feature learning. |
| **EfficientNetB0** | An efficient CNN architecture that balances network depth, width, and input resolution. |

### Model Training

The models were trained using the following configurations:

| Model | Training Epochs |
|---|---:|
| Custom CNN | 10 |
| MobileNetV2 | 15 |
| ResNet50 | 15 |
| EfficientNetB0 | 11 |

Transfer learning models were trained through feature extraction and fine-tuning stages.

## 📊 Results and Model Comparison

The models were evaluated using Accuracy, Precision, Recall, and Macro-F1.

### Evaluation Results

| Model | Accuracy | Precision | Recall | Macro-F1 |
|---|---:|---:|---:|---:|
| Custom CNN | 71.53% | 78.76% | 72.65% | 72.18% |
| MobileNetV2 | 87.92% | 88.30% | 88.39% | 88.15% |
| ResNet50 | **92.57%** | **92.68%** | **92.58%** | **92.61%** |
| EfficientNetB0 | 84.14% | 84.44% | 84.98% | 84.33% |

### Performance Analysis

Based on the evaluation results:

- **ResNet50 achieved the best overall performance**, with 92.57% accuracy and 92.61% Macro-F1.
- **MobileNetV2** achieved the second-best result, with 87.92% accuracy and 88.15% Macro-F1.
- **EfficientNetB0** achieved 84.14% accuracy and 84.33% Macro-F1.
- **Custom CNN** achieved 71.53% accuracy and 72.18% Macro-F1.

These results indicate that transfer learning models performed better than the Custom CNN in this experiment. ResNet50 was the strongest model based on the evaluated metrics.

### Evaluation Visualizations

The repository includes:
- Confusion matrices for all four models.
- Training and validation accuracy curves.
- Training and validation loss curves.
- Model comparison charts.
- Classification reports and evaluation metrics.

Relevant files are available in:
- `plots/`
- `notebook04_outputs/`
- `results/`

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Pillow
- Jupyter Notebook

## 📂 Project Structure

```text
UAP_MachineLearning_FruitQuality/
│
├── assets/
├── configs/
├── dashboard/
├── data/
│   └── test/
├── histories/
├── models/
│   ├── custom_cnn.keras
│   ├── efficientnetb0.keras
│   ├── mobilenetv2.keras
│   └── resnet50.keras
├── notebooks/
├── notebook04_outputs/
├── plots/
├── results/
├── training_histories/
│
├── app.py
├── requirements.txt
├── inspect_backbones.py
├── test_gradcam.py
├── test_gradcam_graph.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shefiramarizcha62-sudo/UAP_MachineLearning_FruitQuality.git
```

Move into the project directory:

```bash
cd UAP_MachineLearning_FruitQuality
```

### 2. Create a Virtual Environment

It is recommended to use Python 3.10.

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Web Application

Start the application using Streamlit:

```bash
streamlit run app.py
```

Open the URL displayed in the terminal. By default, Streamlit runs locally at:

```text
http://localhost:8501
```

## 🌐 Live Demo

**Status:** Not deployed yet.

The web application can currently be run locally by following the installation instructions above.

## 📁 Dataset

The repository includes the test dataset under `data/test/`.

The original training and validation datasets are not included in this repository due to their size.

## 🔍 Explainable AI

Grad-CAM visualizations are included to help interpret which image regions influence the model's predictions.

The generated visualizations are available as `gradcam_*.png` files in the repository.

## 👩‍💻 Author

**Shefira Marizcha**

Informatics Engineering — Universitas Muhammadiyah Malang

---

*This project was developed as part of a Machine Learning practical examination (UAP).* 

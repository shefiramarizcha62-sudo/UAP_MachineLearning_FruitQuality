
from pathlib import Path
import streamlit as st
import tensorflow as tf


# ==========================================
# PATH CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT_DIR / "models"

MODEL_PATHS = {
    "Custom CNN": MODEL_DIR / "custom_cnn.keras",
    "MobileNetV2": MODEL_DIR / "mobilenetv2.keras",
    "ResNet50": MODEL_DIR / "resnet50.keras",
    "EfficientNetB0": MODEL_DIR / "efficientnetb0.keras",
}


# ==========================================
# MODEL LOADER
# ==========================================

@st.cache_resource
def load_model(model_name):

    model_path = MODEL_PATHS.get(model_name)

    if model_path is None:
        raise ValueError(f"Model tidak dikenal: {model_name}")

    if not model_path.exists():
        raise FileNotFoundError(
            f"File model tidak ditemukan: {model_path}"
        )

    model = tf.keras.models.load_model(
        model_path,
        compile=False,
    )

    return model


# ==========================================
# AVAILABLE MODELS
# ==========================================

def get_available_models():

    return [
        model_name
        for model_name, model_path in MODEL_PATHS.items()
        if model_path.exists()
    ]

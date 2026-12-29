
import numpy as np
import tensorflow as tf
import cv2

from dashboard.model_loader import load_model
from dashboard.preprocessing import preprocess_image


# Nama backbone dan feature layer untuk setiap model
GRAD_CAM_CONFIG = {
    "Custom CNN": {
        "type": "custom",
        "feature_layer": "conv2d_3",
    },
    "MobileNetV2": {
        "type": "transfer",
        "backbone": "mobilenetv2_1.00_224",
        "feature_layer": "out_relu",
    },
    "ResNet50": {
        "type": "transfer",
        "backbone": "resnet50",
        "feature_layer": "conv5_block3_out",
    },
    "EfficientNetB0": {
        "type": "transfer",
        "backbone": "efficientnetb0",
        "feature_layer": "top_activation",
    },
}


def build_gradcam_model(model, model_name):
    config = GRAD_CAM_CONFIG.get(model_name)

    if config is None:
        raise ValueError(f"Model tidak dikenal: {model_name}")

    # Custom CNN
    if config["type"] == "custom":
        target_layer = model.get_layer(config["feature_layer"])

        grad_model = tf.keras.Model(
            inputs=model.inputs,
            outputs=[target_layer.output, model.output],
        )

        return grad_model

    # Transfer learning models
    backbone = model.get_layer(config["backbone"])

    # Ambil feature layer dari dalam backbone
    target_layer = backbone.get_layer(config["feature_layer"])

    # Buat feature extractor sampai feature layer
    feature_extractor = tf.keras.Model(
        inputs=backbone.input,
        outputs=target_layer.output,
        name=f"{model_name}_feature_extractor",
    )

    # Hubungkan feature extractor ke input model utama
    features = feature_extractor(
        model.inputs[0],
        training=False,
    )

    # Ambil kembali classifier head dari model asli.
    # Layer dan bobot yang digunakan tetap berasal dari model terlatih.
    backbone_index = model.layers.index(backbone)
    classifier_layers = model.layers[backbone_index + 1:]

    x = features

    for layer in classifier_layers:
        x = layer(x)

    grad_model = tf.keras.Model(
        inputs=model.inputs,
        outputs=[features, x],
        name=f"{model_name}_gradcam",
    )

    return grad_model


def generate_gradcam(image, model_name):
    model = load_model(model_name)
    processed_image = preprocess_image(image, model_name)

    processed_image = tf.convert_to_tensor(
        processed_image,
        dtype=tf.float32,
    )

    grad_model = build_gradcam_model(model, model_name)

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(
            processed_image,
            training=False,
        )

        predicted_index = tf.argmax(
            predictions[0]
        )

        class_score = predictions[:, predicted_index]

    gradients = tape.gradient(
        class_score,
        conv_outputs,
    )

    if gradients is None:
        raise ValueError(
            f"Gradien tidak terhubung ke feature map: {model_name}"
        )

    # Global Average Pooling pada gradients
    pooled_gradients = tf.reduce_mean(
        gradients,
        axis=(0, 1, 2),
    )

    conv_outputs = conv_outputs[0]

    # Weighted combination of feature maps
    heatmap = tf.reduce_sum(
        conv_outputs * pooled_gradients,
        axis=-1,
    )

    # ReLU dan normalisasi
    heatmap = tf.maximum(heatmap, 0)

    max_value = tf.reduce_max(heatmap)

    heatmap = heatmap / (
        max_value + tf.keras.backend.epsilon()
    )

    # Convert heatmap to image
    heatmap = heatmap.numpy()
    heatmap = cv2.resize(heatmap, (224, 224))
    heatmap = np.uint8(255 * heatmap)

    return heatmap


def create_gradcam_overlay(image, heatmap, alpha=0.4):
    original_image = image.convert("RGB").resize((224, 224))
    original_array = np.asarray(
        original_image,
        dtype=np.uint8,
    )

    colored_heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET,
    )

    colored_heatmap = cv2.cvtColor(
        colored_heatmap,
        cv2.COLOR_BGR2RGB,
    )

    overlay = cv2.addWeighted(
        original_array,
        1 - alpha,
        colored_heatmap,
        alpha,
        0,
    )

    return overlay


def extract_gradcam_statistics(heatmap):
    """
    Mengambil statistik numerik dari heatmap Grad-CAM.
    """

    heatmap = np.asarray(heatmap, dtype=np.float32)

    # Normalisasi ke rentang 0–1
    heatmap = heatmap / 255.0

    mean_activation = float(np.mean(heatmap))
    max_activation = float(np.max(heatmap))

    # Area dengan aktivasi minimal 50% dari nilai maksimum
    threshold = 0.5
    highlighted_area = float(
        np.mean(heatmap >= threshold) * 100
    )

    # Membagi heatmap menjadi 3 × 3 region
    height, width = heatmap.shape
    region_activation = {}

    row_labels = ["Top", "Middle", "Bottom"]
    col_labels = ["Left", "Center", "Right"]

    for row in range(3):
        for col in range(3):
            y_start = row * height // 3
            y_end = (row + 1) * height // 3

            x_start = col * width // 3
            x_end = (col + 1) * width // 3

            region = heatmap[
                y_start:y_end,
                x_start:x_end
            ]

            region_activation[
                f"{row_labels[row]}-{col_labels[col]}"
            ] = float(np.mean(region))

    return {
        "mean_activation": mean_activation,
        "max_activation": max_activation,
        "highlighted_area": highlighted_area,
        "region_activation": region_activation,
    }


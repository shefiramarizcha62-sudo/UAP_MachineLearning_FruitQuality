
import numpy as np
import tensorflow as tf
from PIL import Image


IMG_SIZE = (224, 224)


def preprocess_image(image, model_name):
    """
    Preprocessing gambar untuk inference.
    Harus sesuai dengan preprocessing saat training.
    """

    if not isinstance(image, Image.Image):
        image = Image.open(image)

    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    image_array = np.asarray(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    if model_name == "Custom CNN":
        image_array = image_array / 255.0

    elif model_name == "MobileNetV2":
        image_array = tf.keras.applications.mobilenet_v2.preprocess_input(
            image_array
        )

    elif model_name == "ResNet50":
        image_array = tf.keras.applications.resnet50.preprocess_input(
            image_array
        )

    elif model_name == "EfficientNetB0":
        # Pertahankan rentang piksel 0–255.
        image_array = image_array.astype(np.float32)

    else:
        raise ValueError(f"Model tidak dikenal: {model_name}")

    return image_array

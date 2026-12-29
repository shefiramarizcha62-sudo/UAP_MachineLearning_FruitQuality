
import time

import numpy as np

from dashboard.model_loader import load_model
from dashboard.preprocessing import preprocess_image


CLASS_NAMES = ["Fresh", "Rotten", "Formalin-mixed"]


def predict_image(image, model_name):
    """
    Melakukan prediksi kualitas buah menggunakan model yang dipilih.
    """

    # 1. Load model
    model = load_model(model_name)

    # 2. Preprocessing gambar sesuai model
    processed_image = preprocess_image(image, model_name)

    # 3. Jalankan prediksi dan hitung waktu inferensi
    start_time = time.perf_counter()
    predictions = model.predict(processed_image, verbose=0)
    inference_time = time.perf_counter() - start_time

    # 4. Ambil probabilitas setiap kelas
    probabilities = np.asarray(predictions).squeeze()

    if probabilities.ndim != 1 or len(probabilities) != len(CLASS_NAMES):
        raise ValueError(
            f"Output model tidak sesuai. "
            f"Diharapkan {len(CLASS_NAMES)} kelas, "
            f"tetapi mendapat bentuk {np.asarray(predictions).shape}."
        )

    # 5. Tentukan kelas dengan probabilitas tertinggi
    predicted_index = int(np.argmax(probabilities))
    predicted_class = CLASS_NAMES[predicted_index]
    confidence = float(probabilities[predicted_index])

    # 6. Susun hasil prediksi
    probability_dict = {
        class_name: float(probability)
        for class_name, probability in zip(CLASS_NAMES, probabilities)
    }

    return {
        "predicted_class": predicted_class,
        "confidence": confidence,
        "probabilities": probability_dict,
        "inference_time": inference_time,
        "model_used": model_name,
    }


from PIL import Image

from dashboard.gradcam import (
    generate_gradcam,
    create_gradcam_overlay,
)
from dashboard.model_loader import get_available_models


IMAGE_PATH = r"D:\UMM\SEMESTER 7\Mechine Learning\Praktikum\UAP\UAP_MachineLearning_FruitQuality\data\test\Fresh\0aa367acfe_msg5170347760-65543.jpg"


def main():

    image = Image.open(IMAGE_PATH).convert("RGB")

    available_models = get_available_models()

    for model_name in available_models:

        print(f"\nTesting: {model_name}")

        try:
            heatmap = generate_gradcam(
                image,
                model_name,
            )

            overlay = create_gradcam_overlay(
                image,
                heatmap,
            )

            output_path = (
                f"gradcam_{model_name.replace(' ', '_')}.png"
            )

            Image.fromarray(overlay).save(output_path)

            print(f"Berhasil: {output_path}")

        except Exception as error:
            print(f"Gagal: {error}")


if __name__ == "__main__":
    main()

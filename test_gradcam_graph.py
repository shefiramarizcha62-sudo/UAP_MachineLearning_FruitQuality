
import tensorflow as tf

from dashboard.model_loader import load_model, get_available_models

BACKBONES = {
    "MobileNetV2": "mobilenetv2_1.00_224",
    "ResNet50": "resnet50",
    "EfficientNetB0": "efficientnetb0",
}

for model_name, backbone_name in BACKBONES.items():
    print(f"\nTesting: {model_name}")

    model = load_model(model_name)
    backbone = model.get_layer(backbone_name)

    try:
        feature_layer = backbone.get_layer(
            "out_relu" if model_name == "MobileNetV2"
            else "conv5_block3_out" if model_name == "ResNet50"
            else "top_activation"
        )

        feature_model = tf.keras.Model(
            inputs=backbone.input,
            outputs=feature_layer.output
        )

        print("Feature model berhasil dibuat.")
        print("Feature shape:", feature_model.output_shape)

    except Exception as error:
        print("Gagal:", repr(error))

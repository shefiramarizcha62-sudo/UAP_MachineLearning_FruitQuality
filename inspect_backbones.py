
import tensorflow as tf

from dashboard.model_loader import load_model, get_available_models

for model_name in get_available_models():
    print("\n" + "=" * 60)
    print(f"MODEL: {model_name}")
    print("=" * 60)

    model = load_model(model_name)

    print("\nMODEL INPUT:", model.input_shape)
    print("MODEL OUTPUT:", model.output_shape)

    for layer in model.layers:
        print(
            f"\nLayer: {layer.name}"
            f"\nType : {type(layer).__name__}"
            f"\nOutput shape: {getattr(layer, 'output_shape', 'N/A')}"
        )

        if isinstance(layer, tf.keras.Model):
            print("  --- NESTED MODEL ---")

            for sublayer in layer.layers:
                print(
                    f"  {sublayer.name:<40}"
                    f"{type(sublayer).__name__}"
                )

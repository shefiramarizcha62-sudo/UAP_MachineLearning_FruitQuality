
from dashboard.model_loader import load_model, get_available_models


def inspect_layers(model, model_name):
    print(f"\n{'=' * 60}")
    print(f"MODEL: {model_name}")
    print(f"{'=' * 60}")

    for layer in model.layers:
        print(
            f"{layer.name:<40} "
            f"{layer.__class__.__name__:<25} "
            f"{layer.output.shape}"
        )

        # Tampilkan layer di dalam nested model
        if hasattr(layer, "layers"):
            for sublayer in layer.layers:
                if "conv" in sublayer.__class__.__name__.lower():
                    print(
                        f"    {sublayer.name:<36} "
                        f"{sublayer.__class__.__name__:<25} "
                        f"{sublayer.output.shape}"
                    )


if __name__ == "__main__":
    for model_name in get_available_models():
        model = load_model(model_name)
        inspect_layers(model, model_name)

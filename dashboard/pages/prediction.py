import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from PIL import Image
from pathlib import Path

from dashboard.predictor import predict_image
from dashboard.model_loader import get_available_models
from dashboard.gradcam import (
    generate_gradcam,
    extract_gradcam_statistics,
)

CLASS_NAMES = ["Fresh", "Rotten", "Formalin-mixed"]

MODEL_OPTIONS = [
    "Best Model",
    "Custom CNN",
    "MobileNetV2",
    "ResNet50",
    "EfficientNetB0",
]

# Sesuaikan dengan hasil evaluasi Notebook 04.
BEST_MODEL = "ResNet50"

PALETTE = {
    "primary": "#7C9A78",
    "dark": "#3F5141",
    "soft": "#B4C89F",
    "background": "#EEF4EE",
    "text": "#2A322B",
}


# ==========================================
# GET SELECTED IMAGE
# ==========================================

def get_selected_image():

    image_source = st.session_state.get("selected_fruit_image")

    if image_source is None:
        image_source = st.session_state.get("selected_test_image")

    if image_source is None:
        return None

    try:
        if isinstance(image_source, (str, Path)):
            image = Image.open(image_source)
        else:
            image_source.seek(0)
            image = Image.open(image_source)

        return image.convert("RGB")

    except Exception as error:
        st.warning(f"Gagal membaca gambar: {error}")
        return None


# ==========================================
# PLACEHOLDER CHART
# ==========================================

def create_placeholder_chart(message):

    fig = go.Figure()

    fig.add_annotation(
        text=message,
        x=0.5,
        y=0.5,
        xref="paper",
        yref="paper",
        showarrow=False,
        font=dict(
            size=13,
            color=PALETTE["dark"],
        ),
    )

    fig.update_layout(
        height=220,
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
    )

    return fig


# ==========================================
# CLASS PROBABILITY CHART
# ==========================================

def create_probability_chart(probabilities=None):

    if probabilities is None:
        probabilities = {
            class_name: 0
            for class_name in CLASS_NAMES
        }

    fig = go.Figure(
        go.Bar(
            x=list(probabilities.values()),
            y=list(probabilities.keys()),
            orientation="h",
            marker_color=[
                PALETTE["primary"],
                PALETTE["dark"],
                PALETTE["soft"],
            ],
            text=[
                f"{value:.1f}%"
                for value in probabilities.values()
            ],
            textposition="outside",
            textfont=dict(color="#26332A", size=12),
            cliponaxis=False,
        )
    )

    fig.update_layout(
        height=200,
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=10, r=45, t=10, b=35),
        showlegend=False,
        font=dict(
            family="Arial",
            size=12,
            color="#26332A",
        ),
        xaxis=dict(
            range=[0, 110],
            title=None,
            showgrid=True,
            gridcolor="#E8EEE8",
            ticksuffix="%",
            tickfont=dict(color="#26332A"),
        ),
        yaxis=dict(
            title=None,
            autorange="reversed",
            tickfont=dict(color="#26332A"),
        ),
        bargap=0.4,
    )

    return fig

def create_gradcam_region_chart(statistics):

    regions = statistics["region_activation"]

    row_labels = ["Top", "Middle", "Bottom"]
    col_labels = ["Left", "Center", "Right"]

    values = [
        [
            regions[f"{row}-{col}"]
            for col in col_labels
        ]
        for row in row_labels
    ]

    fig = go.Figure(
        go.Heatmap(
            z=values,
            x=["Left", "Center", "Right"],
            y=["Top", "Middle", "Bottom"],
            colorscale=[
                [0, "#EEF4EE"],
                [0.5, "#B4C89F"],
                [1, "#3F5141"],
            ],
            colorbar=dict(
                title=dict(text="Activation", font=dict(color="#26332A")),
                tickfont=dict(color="#26332A"),
            ),
            hovertemplate=(
                "Region: %{y} - %{x}<br>"
                "Activation: %{z:.3f}<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        height=280,
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=10, r=10, t=10, b=10),
        font=dict(
            family="Arial",
            size=12,
            color="#26332A",
        ),
        xaxis=dict(tickfont=dict(color="#26332A")),
        yaxis=dict(tickfont=dict(color="#26332A")),
    )

    return fig

def create_activation_chart(statistics):

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=["Mean Activation", "Highlighted Area"],
            y=[
                statistics["mean_activation"] * 100,
                statistics["highlighted_area"],
            ],
            marker_color=[
                PALETTE["primary"],
                PALETTE["soft"],
            ],
            text=[
                f'{statistics["mean_activation"] * 100:.1f}%',
                f'{statistics["highlighted_area"]:.1f}%',
            ],
            textposition="outside",
            textfont=dict(color="#26332A", size=12),
        )
    )

    fig.update_layout(
        height=220,
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=10, r=10, t=15, b=35),
        showlegend=False,
        font=dict(
            family="Arial",
            size=12,
            color="#26332A",
        ),
        xaxis=dict(
            tickfont=dict(color="#26332A"),
        ),
        yaxis=dict(
            range=[0, 115],
            ticksuffix="%",
            showgrid=True,
            gridcolor="#E8EEE8",
            tickfont=dict(color="#26332A"),
        ),
    )

    return fig


def style_prediction_table(df):
    return (
        df.style
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#435747"),
                    ("color", "#FFFFFF"),
                    ("font-weight", "bold"),
                    ("text-align", "left"),
                    ("padding", "12px"),
                    ("border", "1px solid #D5DED3"),
                ],
            },
            {
                "selector": "td",
                "props": [
                    ("background-color", "#FFFFFF"),
                    ("color", "#26332A"),
                    ("padding", "12px"),
                    ("border", "1px solid #D5DED3"),
                ],
            },
            {
                "selector": "table",
                "props": [
                    ("width", "100%"),
                    ("border-collapse", "collapse"),
                    ("border-radius", "8px"),
                    ("overflow", "hidden"),
                ],
            },
        ])
        .hide(axis="index")
    )

# ==========================================
# MAIN PREDICTION PAGE
# ==========================================

def render_prediction(test_dir=None):

    # ======================================
    # PAGE TITLE
    # ======================================

    st.markdown(
        """
        <div class="prediction-page-title">
            PREDICTION IMAGE FRUIT
        </div>
        """,
        unsafe_allow_html=True,
    )

    image = get_selected_image()

    # ======================================
    # MODEL SELECTION
    # ======================================

    available_models = get_available_models()

    if not available_models:
        st.error(
            "Tidak ada model yang tersedia di folder models/."
        )
        return

    selectable_models = [
        model
        for model in MODEL_OPTIONS
        if model == "Best Model" or model in available_models
    ]

    if BEST_MODEL not in available_models:
        st.warning(
            f"Best Model ({BEST_MODEL}) belum tersedia. "
            "Silakan pilih model lain."
        )

    if "prediction_model_selection" not in st.session_state:
        st.session_state.prediction_model_selection = "Best Model"

    if (
        st.session_state.prediction_model_selection
        not in selectable_models
    ):
        st.session_state.prediction_model_selection = "Best Model"

    selected_model = st.selectbox(
        "Model Selection",
        options=selectable_models,
        key="prediction_model_selection",
        help=(
            "Pilih Best Model untuk menggunakan model "
            "dengan performa evaluasi terbaik."
        ),
    )

    actual_model = (
        BEST_MODEL
        if selected_model == "Best Model"
        else selected_model
    )

    # ======================================
    # RUN INFERENCE
    # ======================================


    prediction_result = None
    gradcam_statistics = None

    if image is not None and actual_model in available_models:
        try:
            with st.spinner(
                f"Melakukan prediksi menggunakan {actual_model}..."
            ):
                prediction_result = predict_image(
                    image,
                    actual_model,
                )

            with st.spinner("Menganalisis aktivasi Grad-CAM..."):
                heatmap = generate_gradcam(
                    image,
                    actual_model,
                )

                gradcam_statistics = extract_gradcam_statistics(
                    heatmap
                )

        except Exception as error:
            st.error(f"Gagal melakukan analisis: {error}")


    # ======================================
    # PREDICTION RESULT DATA
    # ======================================

    if prediction_result is not None:

        predicted_class = prediction_result["predicted_class"]

        confidence = (
            prediction_result["confidence"] * 100
        )

        model_used = prediction_result["model_used"]

        prediction_time = (
            f'{prediction_result["inference_time"]:.3f} seconds'
        )

        probabilities = {
            class_name: probability * 100
            for class_name, probability
            in prediction_result["probabilities"].items()
        }

    else:

        predicted_class = "--"
        confidence = 0.0
        model_used = actual_model
        prediction_time = "--"
        probabilities = None

    # ======================================
    # TOP SECTION
    # ======================================

    left_col, right_col = st.columns(
        [1.05, 1.05],
        gap="medium",
    )

    # ======================================
    # LEFT TOP: IMAGE + RESULT
    # ======================================

    with left_col:

        with st.container(border=True):

            st.markdown("### Prediction Result")

            image_col, result_col = st.columns(
                [1, 1],
                gap="medium",
                vertical_alignment="center",
            )

            with image_col:

                if image is not None:
                    st.image(
                        image,
                        width="stretch",
                    )
                else:
                    st.info(
                        "Pilih gambar melalui sidebar Dataset."
                    )

            with result_col:

                st.markdown("**Predicted Condition**")

                if predicted_class != "--":
                    st.success(predicted_class)
                else:
                    st.markdown("### --")

                st.markdown(
                    f"""
                    <div style="
                        font-size:30px;
                        font-weight:700;
                        color:{PALETTE["primary"]};
                    ">
                        {confidence:.1f}%
                    </div>
                    <div style="color:#777;font-size:13px;">
                        Confidence Score
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.divider()

            st.markdown("### Class Probability")

            st.plotly_chart(
                create_probability_chart(probabilities),
                width="stretch",
                config={"displayModeBar": False},
            )
            
            

    # ======================================
    # RIGHT TOP: GRAD-CAM
    # ======================================

    with right_col:
        with st.container(border=True):
            st.markdown("### Grad-CAM")

            if gradcam_statistics is not None:
                st.plotly_chart(
                    create_gradcam_region_chart(gradcam_statistics),
                    width="stretch",
                    config={"displayModeBar": False},
                )
                st.caption(
                    "Distribusi rata-rata aktivasi Grad-CAM pada sembilan area citra."
                )
            elif image is None:
                st.info("Pilih gambar untuk menampilkan analisis Grad-CAM.")
            else:
                st.info("Analisis Grad-CAM belum tersedia.")

        # ==================================
        # PREDICTION ANALYSIS
        # ==================================

        with st.container(border=True):
            st.markdown("#### Prediction Analysis")

            if gradcam_statistics is not None:
                st.plotly_chart(
                    create_activation_chart(gradcam_statistics),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )

                st.caption(
                    "Mean activation dan area aktivasi "
                    "dengan intensitas minimal 50%."
                )
            else:
                st.plotly_chart(
                    create_placeholder_chart(
                        "Prediction analysis belum tersedia."
                    ),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )



    # ======================================
    # BOTTOM SECTION
    # ======================================

    bottom_left, bottom_right = st.columns(
        [1.3, 1],
        gap="medium",
    )

    with bottom_left:
        with st.container(border=True):
            st.markdown("### Prediction Evaluation")

            if prediction_result is not None:

                sorted_probabilities = sorted(
                    probabilities.items(),
                    key=lambda item: item[1],
                    reverse=True,
                )

                evaluation_data = []

                for rank, (class_name, probability) in enumerate(
                    sorted_probabilities,
                    start=1,
                ):
                    evaluation_data.append({
                        "Rank": rank,
                        "Class": class_name,
                        "Probability": f"{probability:.2f}%",
                        "Status": (
                            "Predicted"
                            if class_name == predicted_class
                            else "Not Predicted"
                        ),
                    })

                evaluation_df = pd.DataFrame(evaluation_data)

                st.table(style_prediction_table(evaluation_df))

            else:
                st.info(
                    "Pilih gambar untuk menampilkan hasil prediksi."
                )

    with bottom_right:
        with st.container(border=True):
            st.markdown("### Prediction Information")

            if prediction_result is not None:

                information_df = pd.DataFrame([
                    {
                        "Information": "Selected Model",
                        "Value": model_used,
                    },
                    {
                        "Information": "Predicted Class",
                        "Value": predicted_class,
                    },
                    {
                        "Information": "Confidence Score",
                        "Value": f"{confidence:.2f}%",
                    },
                    {
                        "Information": "Prediction Time",
                        "Value": str(prediction_time),
                    },
                ])

                st.table(style_prediction_table(information_df))

                st.caption(
                    "Prediksi berdasarkan citra tidak membuktikan "
                    "keamanan pangan atau kandungan formalin "
                    "secara kimiawi."
                )

            else:
                st.info(
                    "Informasi prediksi akan ditampilkan setelah "
                    "gambar diproses."
                )

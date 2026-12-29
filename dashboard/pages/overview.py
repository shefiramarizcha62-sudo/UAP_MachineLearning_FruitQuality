# dashboard/pages/overview.py
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path
from dashboard.styles import AGRI_PALETTE


ROOT_DIR = Path(__file__).resolve().parents[2]
RESNET_HISTORY_PATH = (
    ROOT_DIR / "training_histories" / "resnet50_history.csv"
)

# Data dari hasil preprocessing Notebook 01
DATASET_CLASSES = {
    "Fresh": 3782,
    "Rotten": 3151,
    "Formalin-mixed": 3112,
}

DATASET_SPLIT = {
    "Train": 7031,
    "Validation": 1507,
    "Test": 1507,
}

COLORS = [
    AGRI_PALETTE["primary"],
    AGRI_PALETTE["dark_accent"],
    AGRI_PALETTE["accent_soft"],
]


# ==========================================
# CHART STYLE
# ==========================================


def apply_chart_style(fig, height=300):

    fig.update_layout(
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial",
            color="#26332A",
            size=12,
        ),

        title_font=dict(
            family="Arial",
            color="#26332A",
            size=16,
        ),

        margin=dict(l=35, r=20, t=55, b=45),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.25,
            xanchor="center",
            x=0.5,
            font=dict(
                color="#26332A",
                size=11,
            ),
        ),

        xaxis=dict(
            color="#26332A",
            title_font=dict(color="#26332A"),
            tickfont=dict(color="#26332A"),
            showgrid=False,
        ),

        yaxis=dict(
            color="#26332A",
            title_font=dict(color="#26332A"),
            tickfont=dict(color="#26332A"),
            gridcolor="#D9DED9",
        ),
    )

    return fig


# ==========================================
# KPI
# ==========================================

def render_kpi(label, value, help_text=None):

    st.metric(
        label=label,
        value=value,
        help=help_text,
    )


# ==========================================
# CLASS DISTRIBUTION
# ==========================================

def render_class_distribution():

    fig = px.pie(
        names=list(DATASET_CLASSES.keys()),
        values=list(DATASET_CLASSES.values()),
        hole=0.62,
        color_discrete_sequence=COLORS,
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(
            line=dict(color="#FFFFFF", width=2)
        ),
        hovertemplate="%{label}: %{value:,} images (%{percent})<extra></extra>",
    )

    fig.update_layout(
        title=dict(
            text="Class Distribution",
            x=0.05,
            xanchor="left",
            font=dict(size=15, color="#26332A"),
        ),
        showlegend=True,
    )

    return apply_chart_style(fig, 310)


# ==========================================
# DATASET SPLIT
# ==========================================
def render_split_distribution():

    fig = px.bar(
        x=list(DATASET_SPLIT.keys()),
        y=list(DATASET_SPLIT.values()),
        color=list(DATASET_SPLIT.keys()),
        text=list(DATASET_SPLIT.values()),
        color_discrete_map={
            "Train": "#3F5141",
            "Validation": "#7C9A78",
            "Test": "#B4C89F",
        },
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
    )

    fig.update_layout(
        height=310,
        template="plotly_white",
        showlegend=False,
        margin=dict(l=20, r=20, t=45, b=20),
        xaxis_title=None,
        yaxis_title=None,
    )

    return apply_chart_style(fig, 310)
# ==========================================
# TRAINING LOSS PLACEHOLDER
# ==========================================

@st.cache_data
def load_resnet_history():

    if not RESNET_HISTORY_PATH.exists():
        return pd.DataFrame()

    df = pd.read_csv(RESNET_HISTORY_PATH)
    df.insert(0, "Epoch", range(1, len(df) + 1))

    return df


def render_training_history(df, metric="loss"):

    fig = go.Figure()

    if df.empty:
        fig.add_annotation(
            text="ResNet50 training history belum tersedia.",
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
            showarrow=False,
        )

    else:
        if metric == "loss":
            train_col = "loss"
            val_col = "val_loss"
            title = "Training & Validation Loss"
            y_title = "Loss"
        else:
            train_col = "accuracy"
            val_col = "val_accuracy"
            title = "Training & Validation Accuracy"
            y_title = "Accuracy"

        fig.add_trace(
            go.Scatter(
                x=df["Epoch"],
                y=df[train_col],
                mode="lines+markers",
                name="Training",
                line=dict(color="#3F5141", width=2),
            )
        )

        fig.add_trace(
            go.Scatter(
                x=df["Epoch"],
                y=df[val_col],
                mode="lines+markers",
                name="Validation",
                line=dict(color="#AABEA5", width=2),
            )
        )

        fig.update_layout(
            title=title,
            xaxis_title="Epoch",
            yaxis_title=y_title,
            hovermode="x unified",
        )

        if metric == "accuracy":
            fig.update_yaxes(tickformat=".0%")

    return apply_chart_style(fig, 300)


# ==========================================
# BEST MODEL PLACEHOLDER
# ==========================================

# ==========================================
# MODEL PERFORMANCE COMPARISON
# ==========================================

MODEL_COMPARISON_PATH = (
    ROOT_DIR
    / "notebook04_outputs"
    / "results"
    / "model_comparison.csv"
)


def render_best_model():

    if not MODEL_COMPARISON_PATH.exists():
        fig = go.Figure()
        fig.add_annotation(
            text="Model comparison data belum tersedia.",
            x=0.5, y=0.5,
            xref="paper", yref="paper",
            showarrow=False,
        )
        fig.update_layout(title="Model Performance Comparison")
        return apply_chart_style(fig, 340)

    df = pd.read_csv(MODEL_COMPARISON_PATH)

    metrics = ["Accuracy", "Precision", "Recall", "Macro-F1"]

    fig = go.Figure()

    colors = [
        "#3F5141",
        "#7C9A78",
        "#AABEA5",
        "#B4C89F",
    ]

    for metric, color in zip(metrics, colors):
        fig.add_trace(
            go.Bar(
                x=df["Model"],
                y=df[metric] * 100,
                name=metric,
                marker_color=color,
                hovertemplate=(
                    "%{x}<br>"
                    + metric
                    + ": %{y:.2f}%<extra></extra>"
                ),
            )
        )

    fig.update_layout(
        title="Model Performance Comparison",
        barmode="group",
        yaxis=dict(
            title="Score (%)",
            range=[0, 105],
            ticksuffix="%",
        ),
        xaxis_title=None,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5,
        ),
    )

    return apply_chart_style(fig, 340)

# ==========================================
# MAIN OVERVIEW
# ==========================================

def render_overview():

 
    # ======================================
    # KPI ROW 1: MODEL PERFORMANCE
    # ======================================

    if MODEL_COMPARISON_PATH.exists():
        model_df = pd.read_csv(MODEL_COMPARISON_PATH)

        # Cari model dengan Accuracy tertinggi
        best_model_row = model_df.loc[
            model_df["Accuracy"].idxmax()
        ]

        best_model_name = best_model_row["Model"]
        best_accuracy = f'{best_model_row["Accuracy"]:.2%}'
        best_precision = f'{best_model_row["Precision"]:.2%}'
        best_f1 = f'{best_model_row["Macro-F1"]:.2%}'

    else:
        best_model_name = "N/A"
        best_accuracy = "--"
        best_precision = "--"
        best_f1 = "--"

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    with col1:
        render_kpi(
            "Best Model",
            best_model_name,
            "Model dengan Accuracy tertinggi pada data pengujian."
        )

    with col2:
        render_kpi("Best Accuracy", best_accuracy)

    with col3:
        render_kpi("Best Precision", best_precision)

    with col4:
        render_kpi("Best F1-Score", best_f1)


    # ======================================
    # KPI ROW 2: DATASET SUMMARY
    # ======================================

    col5, col6, col7, col8 = st.columns(4, gap="medium")

    with col5:
        render_kpi("Total Images", "10,045")

    with col6:
        render_kpi("Fresh Images", "3,782")

    with col7:
        render_kpi("Rotten Images", "3,151")

    with col8:
        render_kpi("Formalin-mixed", "3,112")

    st.write("")

    # ======================================
    # MIDDLE SECTION
    # ======================================

    image_col, chart_col = st.columns(
        [1.05, 1.15],
        gap="medium",
    )

    # OVERVIEW IMAGE
    with image_col:

        with st.container(border=True):

            image_path = ROOT_DIR / "assets" / "overview_fruit.png"

            if image_path.exists():
                st.image(
                    str(image_path),
                    use_container_width=True,
                )
            else:
                st.info(
                    "Tambahkan file overview_fruit.png "
                    "ke folder assets."
                )
    # DATASET CHARTS
    with chart_col:

        with st.container(border=True):


            chart1, chart2 = st.columns(2, gap="small")

            with chart1:
                st.plotly_chart(
                    render_class_distribution(),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )

            with chart2:
                st.plotly_chart(
                    render_split_distribution(),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )

    st.write("")

 
    # ======================================
    # BOTTOM SECTION
    # ======================================

    loss_col, performance_col = st.columns(
        [1.5, 1],
        gap="medium",
    )

    with loss_col:
        with st.container(border=True):

            history_df = load_resnet_history()

            # Dua grafik berdampingan dalam satu container
            loss_chart, accuracy_chart = st.columns(2, gap="medium")

            with loss_chart:
                st.plotly_chart(
                    render_training_history(history_df, "loss"),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )

            with accuracy_chart:
                st.plotly_chart(
                    render_training_history(history_df, "accuracy"),
                    use_container_width=True,
                    config={"displayModeBar": False},
                )

    with performance_col:
        with st.container(border=True):
            st.plotly_chart(
                render_best_model(),
                use_container_width=True,
                config={"displayModeBar": False},
            )

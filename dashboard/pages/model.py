from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


ROOT_DIR = Path(__file__).resolve().parents[2]

NOTEBOOK04_DIR = ROOT_DIR / "notebook04_outputs"
RESULTS_DIR = NOTEBOOK04_DIR / "results"
PLOTS_DIR = NOTEBOOK04_DIR / "plots"
CONFUSION_MATRIX_DIR = (
    ROOT_DIR / "notebook04_outputs" / "confusion_matrix"
)
COMPARISON_FILE = RESULTS_DIR / "model_comparison.csv"

MODELS = [
    "Custom CNN",
    "MobileNetV2",
    "ResNet50",
    "EfficientNetB0",
]

MODEL_FILES = [
    "custom_cnn",
    "mobilenetv2",
    "resnet50",
    "efficientnetb0",
]

PALETTE = ["#B4C89F", "#AABEA5", "#7C9A78", "#3F5141"]


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_comparison():
    if not COMPARISON_FILE.exists():
        return pd.DataFrame()

    return pd.read_csv(COMPARISON_FILE)


def find_column(df, names):
    for column in df.columns:
        normalized = (
            str(column)
            .strip()
            .lower()
            .replace("_", " ")
            .replace("-", " ")
        )

        if normalized in names:
            return column

    return None


def get_model_metric(df, model_col, metric_col, model):

    if df.empty or model_col is None or metric_col is None:
        return None

    row = df[
        df[model_col].astype(str).str.strip().str.lower()
        == model.lower()
    ]

    if row.empty:
        return None

    value = pd.to_numeric(
        row.iloc[0][metric_col],
        errors="coerce",
    )

    if pd.isna(value):
        return None

    return float(value)


def normalize_score(value):
    if value is None:
        return None

    if value <= 1:
        return value * 100

    return value


def format_kpi(value):
    if value is None:
        return "—"

    return f"{normalize_score(value):.2f}%"


def render_kpi(label, value, help_text=None):
    st.metric(
        label=label,
        value=value,
        help=help_text,
    )


# ==========================================
# MAIN MODEL PAGE
# ==========================================

def render_model():

    st.markdown(
        '<div class="model-page-title">MODEL INFORMATION & COMPARISON</div>',
        unsafe_allow_html=True,
    )

    df = load_comparison()

    # ======================================
    # IDENTIFY METRIC COLUMNS
    # ======================================

    model_col = find_column(
        df, ["model", "model name", "algorithm"]
    ) if not df.empty else None

    accuracy_col = find_column(
        df, ["accuracy", "acc"]
    ) if not df.empty else None

    precision_col = find_column(
        df, ["precision", "macro precision"]
    ) if not df.empty else None

    recall_col = find_column(
        df, ["recall", "macro recall"]
    ) if not df.empty else None

    f1_col = find_column(
        df, [
            "f1",
            "f1 score",
            "macro f1",
            "f1 score macro",
            "f1 macro",
        ]
    ) if not df.empty else None

    # ======================================
    # DETERMINE BEST MODEL USING MACRO F1
    # ======================================

    best_model = None
    best_accuracy = None
    best_precision = None
    best_recall = None
    best_f1 = None

    if not df.empty and model_col and f1_col:

        numeric_f1 = pd.to_numeric(
            df[f1_col],
            errors="coerce",
        )

        if numeric_f1.notna().any():

            best_index = numeric_f1.idxmax()
            best_row = df.loc[best_index]

            best_model = str(best_row[model_col])

            best_f1 = float(numeric_f1.loc[best_index])

            best_accuracy = (
                pd.to_numeric(
                    pd.Series([best_row[accuracy_col]]),
                    errors="coerce",
                ).iloc[0]
                if accuracy_col else None
            )

            best_precision = (
                pd.to_numeric(
                    pd.Series([best_row[precision_col]]),
                    errors="coerce",
                ).iloc[0]
                if precision_col else None
            )

            best_recall = (
                pd.to_numeric(
                    pd.Series([best_row[recall_col]]),
                    errors="coerce",
                ).iloc[0]
                if recall_col else None
            )

            best_accuracy = (
                float(best_accuracy)
                if pd.notna(best_accuracy) else None
            )

            best_precision = (
                float(best_precision)
                if pd.notna(best_precision) else None
            )

            best_recall = (
                float(best_recall)
                if pd.notna(best_recall) else None
            )

    # ======================================
    # KPI ROW 1 - BEST METRICS
    # ======================================

    kpi_row_1 = st.columns(4, gap="medium")

    best_recall = None

    if not df.empty and recall_col:
        if model_col and accuracy_col:
            best_recall = get_model_metric(
                df,
                model_col,
                recall_col,
                best_model,
            )
        else:
            values = pd.to_numeric(df[recall_col], errors="coerce")
            if values.notna().any():
                best_recall = float(values.max())

    with kpi_row_1[0]:
        render_kpi("Best Accuracy", format_kpi(best_accuracy))

    with kpi_row_1[1]:
        render_kpi("Best Macro Precision", format_kpi(best_precision))

    with kpi_row_1[2]:
        render_kpi("Best Macro Recall", format_kpi(best_recall))

    with kpi_row_1[3]:
        render_kpi("Best Macro F1-Score", format_kpi(best_f1))
        
    # ======================================
    # KPI ROW 2 - INDIVIDUAL MODEL ACCURACY
    # ======================================

    kpi_row_2 = st.columns(4, gap="medium")

    for column, model in zip(kpi_row_2, MODELS):

        model_accuracy = get_model_metric(
            df,
            model_col,
            accuracy_col,
            model,
        )

        with column:
            render_kpi(
                model,
                format_kpi(model_accuracy),
            )
    # ======================================
    # MAIN COMPARISON: CHART AND TABLE
    # ======================================

    chart_col, table_col = st.columns(
        [1, 1],
        gap="medium",
    )

    available = {
        "Accuracy": accuracy_col,
        "Precision": precision_col,
        "Recall": recall_col,
        "F1-Score": f1_col,
    }

    available = {
        key: value
        for key, value in available.items()
        if value is not None
    }

    with chart_col:

        with st.container(border=True):

            st.markdown("### Model Performance Comparison")

            if not df.empty and model_col and available:

                selected = st.multiselect(
                    "Pilih metrik",
                    list(available.keys()),
                    default=list(available.keys()),
                    key="model_metrics_selection",
                )

                if selected:

                    chart_data = df[
                        [model_col] + [
                            available[x] for x in selected
                        ]
                    ].copy()

                    chart_data = chart_data.rename(
                        columns={
                            available[x]: x
                            for x in selected
                        }
                    )

                    chart_data = chart_data.melt(
                        id_vars=model_col,
                        var_name="Metric",
                        value_name="Score",
                    )

                    chart_data["Score"] = pd.to_numeric(
                        chart_data["Score"],
                        errors="coerce",
                    )

                    chart_data["Score"] = chart_data["Score"].apply(
                        normalize_score
                    )

                    fig = px.bar(
                        chart_data,
                        x=model_col,
                        y="Score",
                        color="Metric",
                        barmode="group",
                        text_auto=".2f",
                        color_discrete_sequence=PALETTE,
                    )

                    fig.update_layout(
                        height=390,
                        template="plotly_white",
                        paper_bgcolor="#FFFFFF",
                        plot_bgcolor="#FFFFFF",
                        font=dict(
                            family="Arial",
                            color="#26332A",
                            size=12,
                        ),
                        margin=dict(
                            l=15,
                            r=15,
                            t=25,
                            b=15,
                        ),
                        legend_title="Metric",
                        yaxis=dict(
                            title="Score (%)",
                            range=[0, 105],
                        ),
                    )
                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                        config={"displayModeBar": False},
                    )

                else:
                    st.info("Pilih minimal satu metrik.")

            else:
                st.info(
                    "Grafik perbandingan akan tampil setelah "
                    "hasil evaluasi Notebook 04 tersedia."
                )


    with table_col:
        with st.container(border=True):
            st.markdown("### Comparison Table")

            if not df.empty:
                display_df = df.copy()

                metric_columns = [
                    accuracy_col,
                    precision_col,
                    recall_col,
                    f1_col,
                ]

                for col in metric_columns:
                    if col is not None:
                        display_df[col] = pd.to_numeric(
                            display_df[col],
                            errors="coerce",
                        ).apply(
                            lambda x: (
                                x * 100
                                if pd.notna(x) and x <= 1
                                else x
                            )
                        )

                # Format angka menjadi persentase
                for col in metric_columns:
                    if col is not None:
                        display_df[col] = display_df[col].apply(
                            lambda x: f"{x:.2f}%"
                            if pd.notna(x)
                            else "-"
                        )

                # Tabel dengan tema hijau dan putih
                styled_table = (
                    display_df.style
                    .set_table_styles([
                        {
                            "selector": "th",
                            "props": [
                                ("background-color", "#435747"),
                                ("color", "#FFFFFF"),
                                ("font-weight", "bold"),
                                ("text-align", "center"),
                                ("padding", "12px"),
                                ("border", "1px solid #D5DED3"),
                            ],
                        },
                        {
                            "selector": "td",
                            "props": [
                                ("background-color", "#FFFFFF"),
                                ("color", "#26332A"),
                                ("text-align", "center"),
                                ("padding", "14px 10px"),
                                ("border", "1px solid #D5DED3"),
                            ],
                        },
                        {
                            "selector": "table",
                            "props": [
                                ("width", "100%"),
                                ("border-collapse", "collapse"),
                            ],
                        },
                    ])
                    .hide(axis="index")
                )

                st.table(styled_table)

            else:
                st.info(
                    "Tabel perbandingan model akan tampil "
                    "setelah data evaluasi tersedia."
                )

    # ======================================
    # CONFUSION MATRIX COMPARISON
    # ======================================

    st.markdown("### Confusion Matrix Comparison")

    matrix_cols = st.columns(4, gap="medium")

    for i, model in enumerate(MODELS):

        with matrix_cols[i]:

            with st.container(border=True):

                st.markdown(f"**{model}**")

                matrix_path = (
                    CONFUSION_MATRIX_DIR
                    / f"confusion_matrix_{MODEL_FILES[i]}.png"
                )

                if matrix_path.exists():

                    st.image(
                        str(matrix_path),
                        use_container_width=True,
                    )

                else:

                    st.info(
                        "Confusion Matrix belum tersedia."
                    )
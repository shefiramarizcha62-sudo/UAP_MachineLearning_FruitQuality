
AGRI_PALETTE = {
    "background_light": "#EEF4EE",
    "accent_soft": "#B4C89F",
    "secondary": "#AABEA5",
    "primary": "#7C9A78",
    "dark_accent": "#3F5141",
    "text_dark": "#2A322B",
}

AGRI_COLOR_LIST = [
    "#EEF4EE",
    "#B4C89F",
    "#AABEA5",
    "#7C9A78",
    "#3F5141",
    "#2A322B",
]


def load_css():
    import streamlit as st

    p = AGRI_PALETTE

    st.markdown(
        f"""
        <style>

        /* =====================================
           GLOBAL
        ===================================== */

        .stApp {{
            background: {p["background_light"]};
            color: {p["text_dark"]};
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        .block-container {{
            max-width: 100%;
            padding: 1rem 1.5rem 2rem 1.5rem;
        }}

        h1, h2, h3 {{
            color: {p["dark_accent"]};
        }}

        /* =====================================
           SIDEBAR - FIXED EXPANDED
        ===================================== */

        .st-key-custom_sidebar_expanded {{
            position: fixed !important;
            top: 1rem !important;
            left: 1.7rem !important;

            width: calc(23vw - 1rem) !important;
            height: calc(100vh - 2rem) !important;

            box-sizing: border-box;
            background: {p["dark_accent"]} !important;
            color: #FFFFFF;

            border-radius: 16px;
            padding: 0.8rem 0.9rem;

            overflow-y: auto !important;
            overflow-x: hidden !important;

            z-index: 999;
        }}

        /* =====================================
           SIDEBAR - FIXED COLLAPSED
        ===================================== */

        .st-key-custom_sidebar_collapsed {{
            position: fixed !important;
            top: 1rem !important;
            left: 1.7rem !important;

            width: 5.5vw !important;
            min-width: 64px !important;
            max-width: 88px !important;

            height: calc(100vh - 2rem) !important;

            box-sizing: border-box;
            background: {p["dark_accent"]} !important;
            color: #FFFFFF;

            border-radius: 15px;
            padding: 0.7rem 0.3rem;

            overflow-y: auto !important;
            overflow-x: hidden !important;

            z-index: 999;
        }}

        /* =====================================
           SIDEBAR INNER STRUCTURE
        ===================================== */

        .st-key-custom_sidebar_expanded
        > div[data-testid="stVerticalBlock"],
        .st-key-custom_sidebar_collapsed
        > div[data-testid="stVerticalBlock"] {{
            min-height: calc(100vh - 4rem);
            display: flex;
            flex-direction: column;
            gap: 0.55rem;
        }}

        /* Push author area to bottom */

        .st-key-custom_sidebar_expanded
        div[data-testid="stVerticalBlock"] > div:has(.sidebar-spacer) {{
            flex-grow: 1 !important;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
        }}

        .st-key-custom_sidebar_collapsed
        div[data-testid="stVerticalBlock"] > div:has(.mini-author) {{
            margin-top: auto !important;
        }}

        .sidebar-spacer {{
            min-height: 1rem;
        }}

        /* =====================================
           LOGO
        ===================================== */

        .st-key-custom_sidebar_expanded
        [data-testid="stImage"] img {{
            width: 100%;
            max-width: 145px;
            height: auto;
            object-fit: contain;
        }}

        .st-key-custom_sidebar_collapsed
        [data-testid="stImage"] img {{
            width: 30px;
            height: auto;
            object-fit: contain;
        }}

        /* =====================================
           HEADER ROW
        ===================================== */

        .st-key-custom_sidebar_expanded
        [data-testid="stHorizontalBlock"],
        .st-key-custom_sidebar_collapsed
        [data-testid="stHorizontalBlock"] {{
            align-items: center;
            gap: 0.3rem;
        }}

        .st-key-sidebar_toggle button {{
            background: transparent !important;
            color: #FFFFFF !important;
            border: none !important;
            box-shadow: none !important;

            font-size: 24px !important;
            font-weight: 700 !important;

            min-height: 38px !important;
            padding: 0 !important;
            width: 100%;
        }}

        .st-key-sidebar_toggle button:hover {{
            background: {p["primary"]} !important;
            color: #FFFFFF !important;
        }}

        /* =====================================
           NAVIGATION
        ===================================== */

        .sidebar-section-title {{
            color: {p["accent_soft"]};
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 1.5px;

            margin-top: 0.7rem;
            margin-bottom: 0.25rem;
        }}

        .st-key-custom_sidebar_expanded .stButton {{
            width: 100%;
        }}

        .st-key-custom_sidebar_expanded .stButton > button {{
            width: 100%;
            min-height: 43px;

            border-radius: 9px;
            font-size: 0.9rem;
            font-weight: 600;

            padding: 0.4rem 0.55rem;
            transition: all 0.2s ease;
        }}

        .st-key-custom_sidebar_expanded
        .stButton > button[kind="secondary"] {{
            background: transparent !important;
            color: #EEF4EE !important;
            border: 1px solid rgba(238,244,238,0.4) !important;
        }}

        .st-key-custom_sidebar_expanded
        .stButton > button[kind="secondary"]:hover {{
            background: {p["primary"]} !important;
            color: #FFFFFF !important;
            border-color: {p["accent_soft"]} !important;
        }}

        .st-key-custom_sidebar_expanded
        .stButton > button[kind="primary"] {{
            background: {p["primary"]} !important;
            color: #FFFFFF !important;
            border: 1px solid {p["accent_soft"]} !important;
        }}

        /* =====================================
           COLLAPSED BUTTONS
        ===================================== */

        .st-key-custom_sidebar_collapsed .stButton {{
            width: 100% !important;
        }}

        .st-key-custom_sidebar_collapsed .stButton > button {{
            width: 100% !important;
            min-width: 0 !important;
            min-height: 43px !important;

            background: transparent !important;
            color: #EEF4EE !important;

            border: 1px solid rgba(238,244,238,0.4) !important;
            border-radius: 9px !important;

            box-shadow: none !important;
            opacity: 1 !important;

            padding: 0 !important;
            font-size: 1.15rem !important;
            font-weight: 700 !important;
        }}

        .st-key-custom_sidebar_collapsed
        .stButton > button p,
        .st-key-custom_sidebar_collapsed
        .stButton > button span,
        .st-key-custom_sidebar_collapsed
        .stButton > button div {{
            color: #EEF4EE !important;
            opacity: 1 !important;
        }}

        .st-key-custom_sidebar_collapsed
        .stButton > button:hover {{
            background: {p["primary"]} !important;
            color: #FFFFFF !important;
            border-color: {p["accent_soft"]} !important;
        }}

        .st-key-custom_sidebar_collapsed
        .stButton > button[kind="primary"] {{
            background: {p["primary"]} !important;
            color: #FFFFFF !important;
            border-color: {p["accent_soft"]} !important;
        }}

        /* =====================================
           AUTHOR CARD
        ===================================== */

        .author-card {{
            background: {p["text_dark"]};
            border: 1px solid rgba(180,200,159,0.35);
            border-radius: 11px;

            padding: 1rem;
            margin-top: 0.5rem;

            color: #FFFFFF;
        }}

        .author-label {{
            color: {p["accent_soft"]};
            font-size: 0.67rem;
            font-weight: 800;
            letter-spacing: 1.4px;
            margin-bottom: 0.85rem;
        }}

        .author-name {{
            color: #FFFFFF;
            font-size: 0.92rem;
            font-weight: 800;
            margin-bottom: 0.45rem;
        }}

        .author-program {{
            color: {p["accent_soft"]};
            font-size: 0.76rem;
            font-weight: 700;
            margin-bottom: 0.45rem;
        }}

        .author-university {{
            color: #E7EEE5;
            font-size: 0.68rem;
            line-height: 1.5;
        }}

        .mini-author {{
            background: {p["text_dark"]};
            color: #FFFFFF;
            text-align: center;

            border-radius: 8px;
            padding: 0.65rem 0.2rem;

            font-size: 0.8rem;
            font-weight: 800;
        }}

        /* =====================================
           DATASET PANEL
        ===================================== */

        .st-key-custom_sidebar_expanded
        .stFileUploader {{
            background: rgba(255,255,255,0.07);
            border-radius: 9px;
            padding: 0.35rem;
        }}

        .st-key-custom_sidebar_expanded
        [data-testid="stFileUploaderDropzone"] {{
            background: #EEF4EE;
            border: 1px dashed {p["primary"]};
            border-radius: 8px;
        }}

        .st-key-custom_sidebar_expanded
        [data-testid="stFileUploaderDropzone"] * {{
            color: {p["text_dark"]} !important;
        }}

        .st-key-custom_sidebar_expanded
        [data-testid="stSelectbox"] label {{
            color: #EEF4EE !important;
        }}

        .st-key-custom_sidebar_expanded
        [data-testid="stSelectbox"] div {{
            color: {p["text_dark"]};
        }}

        .st-key-custom_sidebar_expanded hr {{
            border-color: rgba(238,244,238,0.3);
        }}

        /* =====================================
           MAIN HEADER
        ===================================== */

        .dashboard-header {{
            background: {p["dark_accent"]};
            color: #FFFFFF;

            padding: 1.35rem 1.6rem;
            border-radius: 14px;
            margin-bottom: 1.25rem;
        }}

        .dashboard-header h1 {{
            color: #FFFFFF;
            font-size: clamp(1.55rem, 2.5vw, 2.25rem);
            font-weight: 800;
            margin: 0;
        }}

        .dashboard-header p {{
            color: #E2EBDD;
            font-size: 0.92rem;
            margin: 0.55rem 0 0 0;
        }}

        /* =====================================
           KPI
        ===================================== */

        [data-testid="stMetric"] {{
            background: #FFFFFF;
            border: 1px solid {p["secondary"]};
            border-radius: 12px;
            padding: 1rem;
            min-height: 110px;
        }}

        [data-testid="stMetricLabel"] {{
            color: {p["dark_accent"]};
            font-weight: 600;
        }}

        [data-testid="stMetricValue"] {{
            color: {p["text_dark"]};
            font-weight: 800;
        }}

        /* =====================================
           RESPONSIVE
        ===================================== */

        @media (max-width: 768px) {{

            .block-container {{
                padding: 0.7rem 0.65rem 1.5rem 0.65rem;
            }}

            .st-key-custom_sidebar_expanded {{
                left: 0.5rem !important;
                width: 35vw !important;
                min-width: 190px !important;
                max-width: 260px !important;
                top: 0.5rem !important;
                height: calc(100vh - 1rem) !important;
            }}

            .st-key-custom_sidebar_collapsed {{
                left: 0.5rem !important;
                width: 58px !important;
                min-width: 58px !important;
                max-width: 58px !important;
                top: 0.5rem !important;
                height: calc(100vh - 1rem) !important;
            }}

            .dashboard-header {{
                padding: 1rem;
            }}

            .dashboard-header h1 {{
                font-size: 1.45rem;
            }}

            .author-card {{
                padding: 0.75rem;
            }}
        }}

        /* ==============================
        PREDICTION PAGE
        ============================== */

        .prediction-page-title {{
            box-sizing: border-box;
            width: 100%;
            border: 1.5px solid {p["dark_accent"]};
            background: {p["background_light"]};
            color: {p["text_dark"]};
            text-align: center;
            font-size: 1.25rem;
            line-height: 1.4;
            font-weight: 700;
            padding: 10px 16px;
            margin: 0 0 16px 0;
            border-radius: 8px;
        }}

        [data-testid="stVerticalBlockBorderWrapper"] {{
            border-color: {p["secondary"]};
            border-radius: 10px;
        }}

        @media (max-width: 768px) {{
            .prediction-page-title {{
                font-size: 1rem;
                padding: 8px 10px;
                margin-bottom: 12px;
            }}
        }}
        
        /* ==========================================
        MODEL PAGE
        ========================================== */

        .model-page-title {{
            border: 1.5px solid #3F5141;
            background: #EEF4EE;
            color: #2A322B;
            text-align: center;
            font-size: 1.25rem;
            font-weight: 700;
            padding: 12px;
            margin-bottom: 18px;
            border-radius: 8px;
        }}

        @media (max-width: 768px) {{
            .model-page-title {{
                font-size: 1rem;
            }}
        }}
        

        /* ==========================================
        MODEL KPI - MATCH OVERVIEW
        ========================================== */

        .model-kpi-card {{
            background: #FFFFFF;
            border: 1px solid #C8D2C5;
            border-radius: 17px;
            padding: 25px 22px;
            min-height: 145px;
            margin-bottom: 16px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}

        .model-kpi-label {{
            color: #657067;
            font-size: 16px;
            font-weight: 400;
            margin-bottom: 16px;
        }}

        .model-kpi-value {{
            color: #252B26;
            font-size: 34px;
            font-weight: 750;
            line-height: 1.2;
            overflow-wrap: anywhere;
        }}

        .kpi-help {{
            color: #7C9A78;
            cursor: help;
            font-size: 16px;
            margin-left: 4px;
        }}

        @media (max-width: 768px) {{
            .model-kpi-card {{
                min-height: 115px;
                padding: 18px;
            }}

            .model-kpi-value {{
                font-size: 27px;
            }}
        }}


        </style>
        """,
        unsafe_allow_html=True,
    )

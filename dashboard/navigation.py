import streamlit as st
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
LOGO_PATH = ROOT_DIR / "assets" / "lodo 2.png"

PAGES = [
    ("⌂", "Overview"),
    ("⌕", "Prediction"),
    ("▦", "Model"),
]


def change_page(page):
    st.session_state.page = page
    st.rerun()


def select_dataset_mode(mode):
    st.session_state.page = "Prediction"
    st.session_state.prediction_mode = mode
    st.rerun()


def render_author_card():
    st.markdown(
        """
        <div class="author-card">
            <div class="author-label">PROJECT AUTHOR</div>
            <div class="author-name">SHEFIRA MARIZCHA</div>
            <div class="author-program">MACHINE LEARNING 2026</div>
            <div class="author-university">
                UNIVERSITAS MUHAMMADIYAH MALANG
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar():

    expanded = st.session_state.sidebar_expanded

    # Container sidebar
    container_key = (
        "custom_sidebar_expanded"
        if expanded
        else "custom_sidebar_collapsed"
    )

    with st.container(key=container_key):

        # =====================================
        # LOGO + TOGGLE DALAM SATU BARIS
        # =====================================

        if expanded:
            logo_col, toggle_col = st.columns(
                [0.78, 0.22],
                vertical_alignment="center",
                gap="small",
            )
        else:
            logo_col, toggle_col = st.columns(
                [0.55, 0.45],
                vertical_alignment="center",
                gap="small",
            )

        with logo_col:
            if LOGO_PATH.exists():
                st.image(
                    str(LOGO_PATH),
                    width=155 if expanded else 36,
                )
            else:
                st.markdown("🌱")

        with toggle_col:
            toggle_label = "☰" if expanded else "☰"

            if st.button(
                toggle_label,
                key="sidebar_toggle",
                help="Tutup sidebar" if expanded else "Buka sidebar",
                use_container_width=True,
            ):
                st.session_state.sidebar_expanded = not expanded
                st.rerun()

        # =====================================
        # EXPANDED SIDEBAR
        # =====================================

        if expanded:

            st.markdown(
                """
                <div class="sidebar-section-title">
                    NAVIGATION
                </div>
                """,
                unsafe_allow_html=True,
            )

            for icon, page in PAGES:

                if st.button(
                    f"{icon}   {page}",
                    key=f"nav_{page.lower()}",
                    use_container_width=True,
                    type=(
                        "primary"
                        if st.session_state.page == page
                        else "secondary"
                    ),
                ):
                    change_page(page)

            # Dataset dropdown
            with st.expander("📁  Dataset", expanded=False):

                dataset_options = [
                    ("Input Dataset", "Upload"),
                    ("Select Data Test", "Gallery"),
                    ("Open Camera", "Camera"),
                ]

                for label, mode in dataset_options:

                    if st.button(
                        label,
                        key=f"dataset_{mode}",
                        use_container_width=True,
                    ):
                        select_dataset_mode(mode)

            render_author_card()

        # =====================================
        # COLLAPSED SIDEBAR
        # =====================================

        else:

            for icon, page in PAGES:

                if st.button(
                    icon,
                    key=f"mini_{page.lower()}",
                    help=page,
                    use_container_width=True,
                    type=(
                        "primary"
                        if st.session_state.page == page
                        else "secondary"
                    ),
                ):
                    change_page(page)

            if st.button(
                "📁",
                key="mini_dataset",
                help="Dataset",
                use_container_width=True,
            ):
                st.session_state.show_dataset_menu = (
                    not st.session_state.show_dataset_menu
                )
                st.rerun()

            if st.session_state.show_dataset_menu:

                for label, mode in [
                    ("↑", "Upload"),
                    ("▣", "Gallery"),
                    ("◎", "Camera"),
                ]:
                    if st.button(
                        label,
                        key=f"mini_dataset_{mode}",
                        help=mode,
                        use_container_width=True,
                    ):
                        select_dataset_mode(mode)

            st.markdown(
                '<div class="mini-author">SM</div>',
                unsafe_allow_html=True,
            )
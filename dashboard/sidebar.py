
import streamlit as st
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
LOGO_PATH = ROOT_DIR / "assets" / "logo1.png"

MENUS = [
    ("⌂", "Overview"),
    ("⌕", "Prediction"),
    ("▦", "Model"),
]

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


# ==========================================
# SIDEBAR CALLBACKS
# ==========================================

def toggle_sidebar():
    st.session_state.sidebar_expanded = (
        not st.session_state.sidebar_expanded
    )


def change_page(page):
    st.session_state.page = page


def toggle_dataset_menu():
    st.session_state.dataset_menu_open = (
        not st.session_state.dataset_menu_open
    )
    st.session_state.dataset_panel_mode = None

    if st.session_state.dataset_menu_open:
        st.session_state.page = "Prediction"


def set_dataset_mode(mode):
    st.session_state.dataset_panel_mode = mode
    st.session_state.dataset_menu_open = True
    st.session_state.page = "Prediction"


def open_collapsed_dataset():
    st.session_state.dataset_menu_open = True
    st.session_state.dataset_panel_mode = None
    st.session_state.page = "Prediction"
    st.session_state.sidebar_expanded = True


# ==========================================
# AUTHOR CARD
# ==========================================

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


# ==========================================
# TEST DATASET
# ==========================================

def get_test_images(test_dir):
    if not test_dir.exists():
        return []

    return sorted(
        [
            path
            for path in test_dir.rglob("*")
            if path.is_file()
            and path.suffix.lower() in VALID_EXTENSIONS
        ],
        key=lambda path: str(path).lower(),
    )


# ==========================================
# DATASET CONTROLS
# ==========================================

def render_dataset_controls(test_dir):

    mode = st.session_state.dataset_panel_mode

    if st.button(
        "← Kembali ke Dataset",
        key="dataset_back",
        use_container_width=True,
    ):
        st.session_state.dataset_panel_mode = None
        st.rerun()

    st.markdown("---")

    if mode == "Upload":

        st.markdown("**Upload Fruit Image**")

        uploaded = st.file_uploader(
            "Pilih gambar dari perangkat",
            type=["jpg", "jpeg", "png", "bmp", "webp"],
            key="sidebar_upload",
        )

        if uploaded is not None:
            st.image(uploaded, use_container_width=True)
            st.success(f"Gambar dipilih: {uploaded.name}")
            st.session_state.selected_fruit_image = uploaded
            st.session_state.selected_test_image = None
            
    elif mode == "Gallery":

        st.markdown("**Select Test Image**")

        if not test_dir.exists():
            st.error("Folder test tidak ditemukan.")
            st.code(str(test_dir), language="text")
            return

        images = get_test_images(test_dir)

        if not images:
            st.warning("Tidak ada gambar di folder test.")
            return

        image_options = {
            str(path.relative_to(test_dir)): path
            for path in images
        }

        selected = st.selectbox(
            "Pilih nama gambar",
            options=list(image_options.keys()),
            index=None,
            placeholder="Pilih gambar test...",
            key="sidebar_test_select",
        )

        if selected:
            selected_path = image_options[selected]

            st.image(
                str(selected_path),
                use_container_width=True,
            )

            st.caption(f"Kelas folder: {selected_path.parent.name}")
            st.success(f"Gambar dipilih: {selected_path.name}")

            st.session_state.selected_test_image = selected_path
            st.session_state.selected_fruit_image = None
            
    elif mode == "Camera":

        st.markdown("**Camera Input**")

        camera_image = st.camera_input(
            "Ambil gambar buah",
            key="sidebar_camera",
        )

        if camera_image is not None:
            st.image(
                camera_image,
                use_container_width=True,
            )

            st.success("Gambar berhasil diambil.")
            st.session_state.selected_fruit_image = camera_image
            st.session_state.selected_test_image = None

# ==========================================
# MAIN SIDEBAR
# ==========================================

def render_sidebar(test_dir):

    defaults = {
        "sidebar_expanded": True,
        "page": "Overview",
        "dataset_menu_open": False,
        "dataset_panel_mode": None,
        "selected_fruit_image": None,
        "selected_test_image": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    expanded = st.session_state.sidebar_expanded

    sidebar_key = (
        "custom_sidebar_expanded"
        if expanded
        else "custom_sidebar_collapsed"
    )

    with st.container(key=sidebar_key):

        # HEADER: LOGO + TOGGLE
        logo_col, toggle_col = st.columns(
            [0.78, 0.22] if expanded else [0.45, 0.55],
            vertical_alignment="center",
            gap="small",
        )

        with logo_col:
            if LOGO_PATH.exists():
                st.image(
                    str(LOGO_PATH),
                    width=145 if expanded else 30,
                )
            else:
                st.markdown("🌱")

        with toggle_col:
            st.button(
                "☰",
                key="sidebar_toggle",
                help="Tutup sidebar" if expanded else "Buka sidebar",
                use_container_width=True,
                on_click=toggle_sidebar,
            )

        # ==================================
        # EXPANDED SIDEBAR
        # ==================================

        if expanded:

            st.markdown(
                '<div class="sidebar-section-title">NAVIGATION</div>',
                unsafe_allow_html=True,
            )

            for icon, page in MENUS:
                st.button(
                    f"{icon}   {page}",
                    key=f"nav_{page}",
                    use_container_width=True,
                    type=(
                        "primary"
                        if st.session_state.page == page
                        else "secondary"
                    ),
                    on_click=change_page,
                    args=(page,),
                )

            st.button(
                "▤   Dataset",
                key="dataset_toggle",
                use_container_width=True,
                type="secondary",
                on_click=toggle_dataset_menu,
            )

            if st.session_state.dataset_menu_open:

                if st.session_state.dataset_panel_mode is None:

                    dataset_options = [
                        ("Input Dataset", "Upload"),
                        ("Select Data Test", "Gallery"),
                        ("Open Camera", "Camera"),
                    ]

                    for label, mode in dataset_options:
                        st.button(
                            label,
                            key=f"dataset_mode_{mode}",
                            use_container_width=True,
                            on_click=set_dataset_mode,
                            args=(mode,),
                        )

                else:
                    render_dataset_controls(test_dir)

            # Author card at the bottom
            st.markdown(
                '<div class="sidebar-spacer"></div>',
                unsafe_allow_html=True,
            )

            render_author_card()

        # ==================================
        # COLLAPSED SIDEBAR
        # ==================================

        else:

            for icon, page in MENUS:
                st.button(
                    icon,
                    key=f"collapsed_{page}",
                    help=page,
                    use_container_width=True,
                    type=(
                        "primary"
                        if st.session_state.page == page
                        else "secondary"
                    ),
                    on_click=change_page,
                    args=(page,),
                )

            st.button(
                "▤",
                key="collapsed_dataset",
                help="Dataset",
                use_container_width=True,
                on_click=open_collapsed_dataset,
            )

            st.markdown(
                '<div class="mini-author">SM</div>',
                unsafe_allow_html=True,
            )

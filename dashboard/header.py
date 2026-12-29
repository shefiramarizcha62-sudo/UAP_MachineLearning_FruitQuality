
import streamlit as st


def render_header():
    st.markdown(
        """
        <div class="dashboard-header">
            <h1>Dashboard Fruit Quality</h1>
            <p>
                Image-Based Classification of Fruit Freshness Levels
                Using Deep Learning
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

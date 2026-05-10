import streamlit as st

st.set_page_config(
    page_title='Real Estate Dashboard',
    page_icon='🏠',
    layout='wide'
)


st.markdown("""
<style>

/* Hide sidebar navigation */
[data-testid="stSidebarNav"] {
    display: none;
}

/* Hide entire sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Remove spacing from hidden sidebar */
[data-testid="collapsedControl"] {
    display: none;
}

</style>
""", unsafe_allow_html=True)


st.markdown(
    """
    <style>

    .title {
        font-size: 48px;
        font-weight: bold;
        color: #FFD700;
        text-align: center;
        margin-top: 20px;
    }

    .subtitle {
        font-size: 20px;
        color: #D3D3D3;
        text-align: center;
        margin-bottom: 40px;
    }

    .description-box {
        background-color: #1C1F26;
        padding: 30px;
        border-radius: 15px;
        color: white;
        line-height: 1.8;
        font-size: 17px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<div class='title'>🏠 Real Estate Investment Analytics Dashboard</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Data-Driven Property Insights Across Indian Cities</div>",
    unsafe_allow_html=True
)

st.write("")
st.write("")

left_space, col1, col2, right_space = st.columns([1, 1, 1, 1])

with col1:

    if st.button("📊 EDA", use_container_width=True):
        st.switch_page("pages/1_EDA.py")


with col2:

    if st.button("📍 Investment Analysis", use_container_width=True):
        st.switch_page("pages/2_Investment Analysis.py")


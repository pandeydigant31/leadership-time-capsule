"""Professional domain — Purpose, Vision, Brand, Team, Crusades, Money."""
import streamlit as st
from content import CAPSULE
from styles import get_base_styles, render_section_body, render_footer

st.set_page_config(
    page_title="Professional — Time Capsule",
    layout="wide",
    initial_sidebar_state="collapsed",
)

domain = CAPSULE["professional"]
accent = domain["color"]

st.markdown(get_base_styles(), unsafe_allow_html=True)
st.markdown(f'<style>[data-testid="stExpander"] summary p,[data-testid="stExpander"] summary span{{color:{accent} !important;}}</style>', unsafe_allow_html=True)

# Back navigation
if st.button("\u2190 Back to capsule", key="back"):
    st.switch_page("app.py")

# Domain title + divider
st.markdown(
    '<div class="capsule-container fade-section" style="margin-top:20px;">'
    f'<h1 style="color:{accent};font-family:\'Cormorant Garamond\',serif;'
    f'font-size:clamp(36px,4vw,56px);font-weight:300;margin-bottom:0;">'
    f'{domain["label"]}</h1>'
    '<hr class="thin-divider" style="margin:24px 0 40px 0;">'
    '</div>',
    unsafe_allow_html=True,
)

# Collapsible sections
for section in domain["sections"]:
    with st.expander(section["title"]):
        st.markdown(render_section_body(section), unsafe_allow_html=True)

# Footer
st.markdown(
    '<div class="capsule-container">'
    + render_footer(CAPSULE["sealed_date"], CAPSULE["name"])
    + '</div>',
    unsafe_allow_html=True,
)

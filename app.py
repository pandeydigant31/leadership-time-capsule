"""Landing page — Interactive Venn diagram with three clickable regions."""
import streamlit as st
from content import CAPSULE
from styles import get_base_styles

st.set_page_config(
    page_title="Leadership Time Capsule",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_styles(), unsafe_allow_html=True)

# ── Title block ───────────────────────────────────────────────
st.markdown(
    '<div class="capsule-container fade-section" style="text-align:center;padding-top:80px;">'
    '<h1 style="font-family:\'Cormorant Garamond\',serif;font-size:clamp(36px,5vw,56px);'
    'font-weight:300;color:#E8E4DF;margin-bottom:8px;letter-spacing:1px;">'
    f'{CAPSULE["title"]}</h1>'
    '<p style="font-family:\'DM Sans\',sans-serif;font-size:16px;letter-spacing:4px;'
    f'color:#666;margin-bottom:4px;">{CAPSULE["subtitle"]}</p>'
    '<p style="font-family:\'DM Sans\',sans-serif;font-size:12px;letter-spacing:2px;'
    f'color:#444;text-transform:uppercase;">{CAPSULE["name"]} &middot; Sealed {CAPSULE["sealed_date"]}</p>'
    '</div>',
    unsafe_allow_html=True,
)

# ── Description (intro paragraph) ─────────────────────────────
if "description" in CAPSULE:
    st.markdown(
        '<div class="capsule-container fade-section" style="animation-delay:0.2s;'
        'text-align:center;padding:30px 0 0 0;">'
        '<p style="font-family:\'DM Sans\',sans-serif;font-size:clamp(14px,1.1vw,16px);'
        f'color:#888;line-height:1.8;max-width:560px;margin:0 auto;">{CAPSULE["description"]}</p>'
        '</div>',
        unsafe_allow_html=True,
    )

# ── SVG Venn diagram (labels read dynamically from CAPSULE) ──
PC = CAPSULE["personal"]["color"]
RC = CAPSULE["professional"]["color"]
BC = CAPSULE["balance"]["color"]
PL = CAPSULE["personal"]["label"]
RL = CAPSULE["professional"]["label"]
BL = CAPSULE["balance"]["label"]

# Adjust balance label font size for longer text
bl_font = "14" if len(BL) > 8 else "17"

venn_svg = (
    '<div style="text-align:center;padding:40px 0;">'
    '<svg class="venn-svg" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" '
    'style="max-width:520px;width:90%;height:auto;display:inline-block;">'
    '<defs>'
    f'<radialGradient id="glowP" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{PC}" stop-opacity="0.22"/><stop offset="100%" stop-color="{PC}" stop-opacity="0.04"/></radialGradient>'
    f'<radialGradient id="glowR" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{RC}" stop-opacity="0.22"/><stop offset="100%" stop-color="{RC}" stop-opacity="0.04"/></radialGradient>'
    '<clipPath id="clipLeft"><circle cx="220" cy="200" r="155"/></clipPath>'
    '</defs>'
    f'<circle cx="220" cy="200" r="155" fill="url(#glowP)" stroke="{PC}" stroke-opacity="0.25" stroke-width="1"/>'
    f'<text x="155" y="205" font-family="Cormorant Garamond,serif" font-size="20" fill="{PC}" text-anchor="middle" opacity="0.85">{PL}</text>'
    f'<circle cx="380" cy="200" r="155" fill="url(#glowR)" stroke="{RC}" stroke-opacity="0.25" stroke-width="1"/>'
    f'<text x="445" y="205" font-family="Cormorant Garamond,serif" font-size="20" fill="{RC}" text-anchor="middle" opacity="0.85">{RL}</text>'
    f'<circle cx="380" cy="200" r="155" clip-path="url(#clipLeft)" fill="{BC}" opacity="0.10"/>'
    f'<text x="300" y="205" font-family="Cormorant Garamond,serif" font-size="{bl_font}" fill="{BC}" text-anchor="middle" opacity="0.9">{BL}</text>'
    '</svg>'
    '</div>'
)

st.markdown(venn_svg, unsafe_allow_html=True)

# ── Navigation buttons (same-tab) ────────────────────────────
st.markdown(
    '<style>'
    '[data-testid="stHorizontalBlock"] [data-testid="stButton"] button{'
    'background:transparent !important;'
    'border:1px solid rgba(255,255,255,0.08) !important;'
    'border-radius:2px !important;'
    'font-family:"Cormorant Garamond",serif !important;'
    'font-size:20px !important;'
    'font-weight:400 !important;'
    'letter-spacing:3px !important;'
    'text-transform:none !important;'
    'padding:14px 0 !important;'
    'transition:all 0.3s ease !important;}'
    '[data-testid="stHorizontalBlock"] [data-testid="stButton"] button:hover{'
    'background:rgba(255,255,255,0.04) !important;'
    'border-color:rgba(255,255,255,0.2) !important;}'
    f'[data-testid="stHorizontalBlock"] > div:nth-child(2) button{{color:{PC} !important;}}'
    f'[data-testid="stHorizontalBlock"] > div:nth-child(3) button{{color:{BC} !important;}}'
    f'[data-testid="stHorizontalBlock"] > div:nth-child(4) button{{color:{RC} !important;}}'
    '</style>',
    unsafe_allow_html=True,
)

_, left, mid, right, _ = st.columns([1.5, 1, 1, 1, 1.5])
with left:
    if st.button(PL, key="go_personal", use_container_width=True):
        st.switch_page("pages/1_Personal.py")
with mid:
    if st.button(BL, key="go_balance", use_container_width=True):
        st.switch_page("pages/3_Balance.py")
with right:
    if st.button(RL, key="go_professional", use_container_width=True):
        st.switch_page("pages/2_Professional.py")

# ── Epigraph ─────────────────────────────────────────────────
st.markdown(
    '<div class="capsule-container fade-section" style="animation-delay:0.6s;'
    'text-align:center;padding:60px 0 100px 0;">'
    '<p style="font-family:\'Cormorant Garamond\',serif;font-style:italic;'
    'font-size:clamp(16px,1.4vw,20px);color:#888;line-height:1.8;'
    f'max-width:500px;margin:0 auto;">{CAPSULE["epigraph"]["quote"]}</p>'
    '<p style="font-family:\'DM Sans\',sans-serif;font-size:12px;color:#444;'
    f'margin-top:16px;letter-spacing:1px;">{CAPSULE["epigraph"]["attribution"]}</p>'
    '</div>',
    unsafe_allow_html=True,
)

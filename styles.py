"""Shared CSS, Google Fonts, and HTML rendering helpers for the Time Capsule."""


_BASE_STYLES = (
    '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond'
    ':ital,wght@0,300;0,400;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500'
    '&display=swap" rel="stylesheet">'
    '<style>'
    '#MainMenu {display:none !important;}'
    'footer {display:none !important;}'
    'header {display:none !important;}'
    '[data-testid="stSidebar"] {display:none !important;}'
    '[data-testid="stSidebarNav"] {display:none !important;}'
    'section[data-testid="stSidebar"] {display:none !important;}'
    '[data-testid="collapsedControl"] {display:none !important;}'
    'a.stHeaderActionElements,h1 a,h2 a,h3 a{display:none !important;}'
    '.stDeployButton {display:none !important;}'
    '[data-testid="stToolbar"] {display:none !important;}'
    '#stDecoration {display:none !important;}'
    '.viewerBadge_container__r5tak {display:none !important;}'
    '.stAppDeployButton {display:none !important;}'
    '[data-testid="manage-app-button"] {display:none !important;}'
    '.stApp,[data-testid="stAppViewContainer"]{background-color:#0A0A0A !important;}'
    '[data-testid="stHeader"]{background-color:transparent !important;}'
    'html,body,p,span,div,li{font-family:"DM Sans",sans-serif;color:#E8E4DF;}'
    'h1,h2,h3{font-family:"Cormorant Garamond",serif;font-weight:300;color:#E8E4DF;}'
    '.capsule-container{max-width:680px;margin:0 auto;padding:0 24px;}'
    '.capsule-container p{font-family:"DM Sans",sans-serif;font-size:clamp(15px,1.1vw,18px);line-height:1.75;margin-bottom:1.2em;color:#E8E4DF;}'
    '.capsule-container p.rhetorical{font-style:italic;color:#C0BCB6;margin:1.6em 0;}'
    '.section-title{font-family:"Cormorant Garamond",serif;font-weight:400;font-size:clamp(24px,2.5vw,32px);margin-bottom:24px;letter-spacing:0.5px;}'
    '@keyframes fadeInUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}'
    '.fade-section{opacity:0;animation:fadeInUp 0.6s ease forwards;}'
    '.thin-divider{border:none;border-top:1px solid #222;margin:24px 0;}'
    '.capsule-footer{font-family:"DM Sans",sans-serif;font-size:12px;color:#444;letter-spacing:1px;text-align:center;padding:40px 0 80px;}'
    # Back button styling (small, muted, uppercase)
    '[data-testid="stButton"] button{background:none !important;border:none !important;'
    'font-family:"DM Sans",sans-serif !important;font-size:11px !important;'
    'letter-spacing:2px;text-transform:uppercase;color:#555 !important;padding:4px 0 !important;}'
    '[data-testid="stButton"] button:hover{color:#999 !important;background:none !important;border:none !important;}'
    # Expander styling — match dark theme
    '[data-testid="stExpander"]{border:none !important;background:transparent !important;}'
    '[data-testid="stExpander"] details{border:1px solid rgba(255,255,255,0.06) !important;border-radius:4px !important;background:transparent !important;}'
    '[data-testid="stExpander"] details[open]{background:rgba(255,255,255,0.02) !important;}'
    '[data-testid="stExpander"] summary{font-family:"Cormorant Garamond",serif !important;font-weight:400 !important;font-size:clamp(22px,2.2vw,28px) !important;letter-spacing:0.5px;padding:12px 16px !important;}'
    '[data-testid="stExpander"] summary span{color:#E8E4DF !important;}'
    '[data-testid="stExpander"] summary svg{stroke:#444 !important;}'
    '[data-testid="stExpander"] details[open] summary{margin-bottom:8px;border-bottom:1px solid rgba(255,255,255,0.04);}'
    '@media(max-width:768px){.capsule-container{padding:0 16px;}.section-title{font-size:24px !important;}}'
    '</style>'
)


def get_base_styles():
    """Return Google Fonts link + full CSS for the dark cosmos-inspired theme."""
    return _BASE_STYLES


def render_section_body(section):
    """Return HTML for a section's paragraphs (no title — used inside expanders)."""
    paras = []
    for p in section["paragraphs"]:
        cls = ' class="rhetorical"' if len(p) < 30 else ""
        paras.append(f"<p{cls}>{p}</p>")
    return f'<div class="capsule-container fade-section">{"".join(paras)}</div>'


def render_footer(sealed_date="March 2026", name="Meenakshi"):
    """Return the sealed footer with thin divider."""
    return (
        '<hr class="thin-divider" style="margin-top:60px;">'
        f'<p class="capsule-footer">{sealed_date} &middot; {name}</p>'
    )

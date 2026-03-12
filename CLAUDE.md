# Meenakshi's Leadership Time Capsule — 2026→2046

## Project Overview

Build a Streamlit multi-page app that presents Meenakshi's 20-year leadership time capsule. The experience has **two layers**:

1. **Landing page** — An interactive Venn diagram with three clickable regions: Personal, Professional, and Balance (the intersection).
2. **Content pages** — Each region opens a dedicated scroll page showing that domain's sections.

The app will be shared with her professor and MBA classmates. It must feel like a designed artifact — not a class assignment.

## Architecture

```
time-capsule/
├── app.py              # Landing page with Venn diagram
├── pages/
│   ├── 1_Personal.py
│   ├── 2_Professional.py
│   └── 3_Balance.py
├── content.py          # All content lives here (already complete)
├── styles.py           # Shared CSS + HTML helpers (optional, but keeps pages DRY)
├── requirements.txt
└── README.md
```

Use Streamlit's native **multi-page app** structure (`pages/` directory). The landing page is `app.py`. Each content page is a file in `pages/`.

## Design Direction: Cosmos.so-Inspired Minimal

**Reference:** [cosmos.so](https://cosmos.so/) — dark, typographically-led, poetic, generous whitespace, scroll-driven.

### Core Design Rules

1. **Dark background** — `#0A0A0A` base. Never white.
2. **Typography is the hero** — Import two Google Fonts via `<link>` in `st.markdown`:
   - Headings: `Cormorant Garamond` (elegant serif) or `Playfair Display`
   - Body: `DM Sans` or `Outfit` (clean sans)
   - Do NOT use Inter, Roboto, Arial, or system fonts.
3. **Generous whitespace** — Minimum `80px` vertical padding between sections. Content max-width `680px`, centered.
4. **Three-color accent system** — Each domain has its own muted accent:
   - Personal: warm gold `#C9A96E`
   - Professional: muted blue `#A0B4D4`
   - Balance: soft lavender `#B8A9C9`
   - Text: off-white `#E8E4DF`
5. **Subtle motion** — CSS `@keyframes fadeInUp` with staggered `animation-delay`. No JS dependencies.
6. **Thin dividers** — `1px` lines or small `·` between sub-sections. No cards, no shadows, no borders.
7. **No Streamlit chrome** — Hide hamburger menu, footer, header, sidebar toggle, and page navigation with CSS. Navigation is ONLY through the Venn diagram or back buttons.
8. **Full-width layout** — `st.set_page_config(layout="wide")` on every page.

### What to Avoid

- Streamlit's default light theme
- Cards, boxes, rounded corners, shadows
- Emoji as decoration
- Sidebars or visible page nav
- Generic AI aesthetics (purple gradients, card grids)
- Any chart library — all visuals are pure HTML/CSS

## Page 1: Landing Page (`app.py`)

### The Venn Diagram

Build an **interactive SVG Venn diagram** rendered via `st.markdown(unsafe_allow_html=True)`.

**Layout:**
- Two overlapping circles (Personal on left, Professional on right)
- The overlap region is labeled "Balance"
- Each region is clickable and navigates to the corresponding page

**Implementation approach — use one of these:**

**Option A (Preferred): SVG with embedded `<a>` links**
```html
<svg viewBox="0 0 600 400" ...>
  <a href="/Personal">
    <circle cx="220" cy="200" r="160" fill="#C9A96E" opacity="0.15" />
  </a>
  <a href="/Professional">
    <circle cx="380" cy="200" r="160" fill="#A0B4D4" opacity="0.15" />
  </a>
  <!-- Balance label in the intersection -->
  <a href="/Balance">
    <text x="300" y="200">Balance</text>
  </a>
</svg>
```

The SVG links use Streamlit's multi-page routing: `/Personal`, `/Professional`, `/Balance` map to the files in `pages/`.

**Option B: Streamlit buttons styled to look minimal**
If SVG links don't work in Streamlit's iframe, fall back to three `st.button` elements arranged with `st.columns`, styled via CSS to look like the Venn diagram. Use `st.switch_page()` on click.

**Landing page also includes:**
- Title: "A Leadership Time Capsule" in large serif
- Subtitle: "2026 → 2046"
- Author line: "Meenakshi · Sealed March 2026"
- Epigraph quote below the diagram
- The Venn diagram is the HERO element — centered, ~400px tall, visually dominant

### Venn Diagram Design Details

- Circles should have a subtle glow or soft gradient fill, not flat color
- Use `mix-blend-mode: screen` or similar for the overlap region
- On hover, each region should brighten slightly (CSS `:hover` on the SVG elements)
- Labels ("Personal", "Professional", "Balance") should use the serif heading font
- The diagram should feel organic and alive, not like a textbook illustration
- Keep it elegant — thin strokes (`1px`, `#333`), low opacity fills

## Pages 2-4: Content Pages

Each content page (`1_Personal.py`, `2_Professional.py`, `3_Balance.py`) follows the same template:

### Page Structure

```
[← Back to capsule]          ← subtle link back to landing page

DOMAIN TITLE                  ← large serif heading in domain's accent color
thin horizontal line

Section Title                 ← medium serif, accent color
paragraph                     ← body text, off-white, max-width 680px
paragraph
paragraph
                              ← generous vertical space
Section Title
paragraph
paragraph

...repeat for all sections...

──────────────────
Sealed March 2026 · Meenakshi
```

### Content Rendering Rules

1. Read sections from `content.py` → `CAPSULE["personal"]["sections"]` (etc.)
2. Each section has `title` and `paragraphs` (list of strings)
3. Render each paragraph as its own `<p>` tag — do NOT join them
4. Short paragraphs (under ~30 chars, like "Keep reading." or "Protect that." or "That story stuck.") should render in **italic** as standalone lines — they're intentional rhetorical beats, not incomplete thoughts
5. Section titles use the domain's accent color
6. Add `animation-delay` incrementally per section for staggered fade-in

### Back Navigation

Each content page has a subtle back link at the top: `← Back to capsule`
Use `st.switch_page("app.py")` or an `<a href="/">` link. Style it small, muted, uppercase tracking.

## Shared CSS (`styles.py`)

Create a helper module that returns the CSS `<style>` block + Google Fonts `<link>`. Each page imports and injects it. This avoids duplicating ~80 lines of CSS across four files.

```python
# styles.py
def get_base_styles():
    return """
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
    <style>
        /* ... all shared CSS ... */
    </style>
    """

def render_section(section, accent_color, delay_index):
    """Returns HTML string for one content section."""
    ...

def render_back_link():
    """Returns HTML for the back navigation."""
    ...
```

## Implementation Rules

1. **All styling via `st.markdown(unsafe_allow_html=True)`** — no external CSS files, no Streamlit theming.
2. **Content is 100% driven by `content.py`** — if a section is added/removed from the dict, the page adapts. No hardcoded content in the page files.
3. **Hide ALL Streamlit chrome** — hamburger, footer, header, sidebar, page nav links. CSS:
   ```css
   #MainMenu {visibility: hidden;}
   footer {visibility: hidden;}
   header {visibility: hidden;}
   [data-testid="stSidebar"] {display: none;}
   [data-testid="stSidebarNav"] {display: none;}
   section[data-testid="stSidebar"] {display: none;}
   ```
4. **Mobile responsive** — text sizing clamps, single column, Venn diagram scales down.
5. **Total code target:** ~150 lines for `app.py`, ~80 lines per content page, ~60 lines for `styles.py`. Keep it lean.

## `requirements.txt`

```
streamlit>=1.30.0
```

## `README.md`

```markdown
# Leadership Time Capsule — Meenakshi

An interactive time capsule exploring personal, professional, and balanced leadership over the next 20 years.

## Run locally
pip install -r requirements.txt
streamlit run app.py

## Deploy
Push to GitHub → connect at share.streamlit.io

## Edit content
All content lives in `content.py`. Edit that file, refresh the browser.
```

## Quality Checklist

- [ ] Landing page shows an elegant, interactive Venn diagram — not buttons, not a list
- [ ] Clicking each Venn region navigates to the correct content page
- [ ] Each content page renders all sections from `content.py` dynamically
- [ ] Short standalone paragraphs render in italics (rhetorical beats)
- [ ] Back navigation works from every content page
- [ ] No visible Streamlit UI (no hamburger, no footer, no sidebar, no page nav)
- [ ] Dark theme throughout, accent colors per domain
- [ ] Typography feels editorial — serif headings, sans body, generous spacing
- [ ] Fade-in animations on page load
- [ ] Works on mobile
- [ ] Adding a new section to `content.py` automatically appears on the page
- [ ] Total files: `app.py` + `pages/` (3 files) + `content.py` + `styles.py` + `requirements.txt` + `README.md`

import streamlit as st
import streamlit.components.v1 as components
import ollama
import html

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="CalmText",
    page_icon="🧠",
    layout="wide"
)

# ------------------------------------------------
# SESSION STATE
# ------------------------------------------------

if "mode" not in st.session_state:
    st.session_state.mode = "Simplify"

# ------------------------------------------------
# MODES
# ------------------------------------------------

MODES = [
    "Simplify",
    "ADHD-friendly",
    "Dyslexia-friendly",
    "Calm tone",
    "Bullet summary"
]

# ------------------------------------------------
# MODE-SPECIFIC INSTRUCTIONS
# ------------------------------------------------

MODE_INSTRUCTIONS = {

    "Simplify": """
- Rewrite using simpler language.
- Keep the meaning fully accurate.
- Make the text easier to understand.
- Use short paragraphs.
- NO bullet points.
""",

    "ADHD-friendly": """
- Break information into very small sections.
- Use short paragraphs.
- Use bullets when useful.
- Highlight important actions clearly.
- Reduce cognitive overload.
- Make the text easy to scan quickly.
- NO bullet points.
""",

    "Dyslexia-friendly": """
- Use short sentences.
- Put important ideas on separate lines.
- Avoid large walls of text.
- Use simple and familiar words.
- Keep formatting visually clean.
- Add spacing naturally between ideas.
- NO bullet points.
""",

    "Calm tone": """
- Rewrite in a calm and emotionally neutral tone.
- Reduce stress-inducing wording.
- Keep the message reassuring and clear.
- Avoid dramatic language.
- NO bullet points.
""",

    "Bullet summary": """
- Convert the text into concise bullet points.
- Keep only the most important information.
- Make the result extremely scannable.
- Prioritize clarity over detail.
"""
}

# ------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------

st.markdown("""
<style>

/* ------------------------------------------------ */
/* FONT IMPORT */
/* ------------------------------------------------ */

@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@400;500;600;700&display=swap');

/* ------------------------------------------------ */
/* ROOT */
/* ------------------------------------------------ */

html, body, [class*="css"] {

    background: #FCFBF8 !important;
    color: #111111 !important;
    font-family: 'Inter', sans-serif !important;
}

.stApp {

    background: #FCFBF8 !important;
}

/* ------------------------------------------------ */
/* LAYOUT */
/* ------------------------------------------------ */

.block-container {

    max-width: 980px !important;

    padding-top: 0.4rem !important;
    padding-bottom: 0rem !important;
}

/* ------------------------------------------------ */
/* HIDE STREAMLIT */
/* ------------------------------------------------ */

#MainMenu,
footer,
header {

    visibility: hidden;
}

label[data-testid="stWidgetLabel"] {

    display: none !important;
}

/* ------------------------------------------------ */
/* BADGE */
/* ------------------------------------------------ */

.badge {

    display: inline-flex;

    align-items: center;
    justify-content: center;

    padding: 0.45rem 0.95rem;

    border-radius: 999px;

    border: 1px solid #D7E3D6;

    background: #EEF3EA;

    color: #355E3B;

    font-size: 0.76rem;

    font-weight: 600;

    letter-spacing: 0.01em;

    margin-bottom: 1rem;
}

/* ------------------------------------------------ */
/* TITLE */
/* ------------------------------------------------ */

h1 {

    font-family: 'DM Serif Display', serif !important;

    font-size: 4rem !important;

    line-height: 1 !important;

    font-weight: 400 !important;

    color: #111111 !important;

    margin-bottom: 0.15rem !important;

    letter-spacing: -0.04em !important;
}

.ai-green {

    color: #4C8B50 !important;
}

/* ------------------------------------------------ */
/* SUBTITLE */
/* ------------------------------------------------ */

.hero-subtitle {

    font-family: 'DM Serif Display', serif;

    color: #181818;

    font-size: 1.35rem;

    line-height: 1.15;

    margin-top: 0rem;

    margin-bottom: 0.7rem;
}

/* ------------------------------------------------ */
/* GREEN INFO */
/* ------------------------------------------------ */

.green-info {

    color: #3F7C47;

    font-size: 1rem;

    line-height: 1.5;

    font-weight: 500;

    margin-top: 0rem;

    margin-bottom: 1.9rem;
}

/* ------------------------------------------------ */
/* SECTION LABELS */
/* ------------------------------------------------ */

.section-label,
.mode-title {

    color: #181818;

    font-size: 1.05rem;

    font-weight: 600;

    letter-spacing: -0.01em;
}

.section-label {

    margin-bottom: 0.45rem;
}

.mode-title {

    margin-top: 0.3rem;

    margin-bottom: 0.7rem;
}

/* ------------------------------------------------ */
/* TEXTAREA */
/* ------------------------------------------------ */


.stTextArea textarea {

    background: #FFFFFF !important;

    color: #111111 !important;

    border: 1.5px solid #CFC8BE !important;

    border-radius: 22px !important;

    padding: 1.2rem !important;

    font-size: 1.03rem !important;

    line-height: 1.8 !important;

    min-height: 140px !important;

    resize: vertical !important;

    box-shadow: none !important;

    transition:
        border-color 120ms ease,
        box-shadow 120ms ease !important;
}
/* ------------------------------------------------ */
/* TEXTAREA STATES */
/* ------------------------------------------------ */

.stTextArea textarea:focus,
.stTextArea textarea:active,
.stTextArea textarea:focus-visible {

    border: 1.5px solid #4C8B50 !important;

    outline: none !important;

    box-shadow:
        0 0 0 4px rgba(76,139,80,0.10) !important;
}

/* ------------------------------------------------ */
/* PLACEHOLDER */
/* ------------------------------------------------ */

textarea::placeholder {

    color: #999999 !important;
}

textarea:not(:placeholder-shown)::placeholder {

    opacity: 0 !important;
}

/* ------------------------------------------------ */
/* CAPTION */
/* ------------------------------------------------ */

.stCaption {

    color: #8B8B8B !important;

    font-size: 0.88rem !important;

    margin-top: 0.35rem !important;

    margin-bottom: 0.4rem !important;
}

/* ------------------------------------------------ */
/* MODE BUTTONS */
/* ------------------------------------------------ */

button[kind="secondary"] {

    width: 100% !important;

    height: 58px !important;

    border-radius: 18px !important;

    border: 1.5px solid #222222 !important;

    background: #FFFFFF !important;

    color: #111111 !important;

    font-size: 0.98rem !important;

    font-weight: 500 !important;

    white-space: nowrap !important;

    box-shadow: none !important;

    transition:
        border-color 120ms ease,
        background-color 120ms ease !important;
}

button[kind="secondary"]:hover {

    border-color: #4C8B50 !important;

    background: #FAFCF8 !important;
}

/* ------------------------------------------------ */
/* ACTIVE MODE BUTTONS */
/* ------------------------------------------------ */

button[kind="primary"] {

    width: 100% !important;

    height: 58px !important;

    border-radius: 18px !important;

    background: #F2F0E3 !important;

    border: 1.5px solid #4C8B50 !important;

    color: #356B3C !important;

    font-size: 0.98rem !important;

    font-weight: 600 !important;

    box-shadow: none !important;
}

/* ------------------------------------------------ */
/* TRANSFORM BUTTON */
/* ------------------------------------------------ */

.transform-cta {

    margin-top: 0.8rem;
   
    
   
    
}

/* ONLY THIS BUTTON IS GREEN */

.transform-cta button[kind="primary"] {

    width: 100% !important;

    height: 72px !important;

    border-radius: 20px !important;

    border: none !important;

    background: linear-gradient(
        180deg,
        #6BAF67 0%,
        #5A9F56 100%
    ) !important;

    color: #FFFFFF !important;

    font-size: 1.08rem !important;

    font-weight: 700 !important;

    letter-spacing: -0.02em !important;

    box-shadow:
        0 10px 24px rgba(75,143,71,0.24) !important;

    transition:
        transform 120ms ease,
        box-shadow 120ms ease,
        background 120ms ease !important;
}

.transform-cta button[kind="primary"]:hover {

    background: linear-gradient(
        180deg,
        #74B96F 0%,
        #569652 100%
    ) !important;

    transform: translateY(-1px);

    box-shadow:
        0 14px 30px rgba(90,159,86,0.18) !important;
}

.transform-cta button[kind="primary"]:active {

    transform: translateY(0px);
}

.transform-cta button[kind="primary"]:disabled {

    background: #BDBDBD !important;

    box-shadow: none !important;

    color: white !important;
}

/* ------------------------------------------------ */
/* SPINNER */
/* ------------------------------------------------ */

div[data-testid="stSpinner"] {

    color: #4C8B50 !important;

    font-weight: 600 !important;

    font-size: 0.95rem !important;
}

div[data-testid="stSpinner"] svg {

    stroke: #4C8B50 !important;
}

/* ------------------------------------------------ */
/* RESULTS */
/* ------------------------------------------------ */

.result-title {

    font-size: 1rem;

    font-weight: 700;

    color: #111111;

    margin-top: 0.7rem;
}

.result-box {

    background: #FFFFFF;

    border: 1px solid #D9D9D9;

    border-radius: 20px;

    padding: 1.2rem;

    line-height: 1.8;

    margin-top: 0.5rem;

    color: #111111;
    
}
.bullet-mode {

    white-space: pre-wrap;
}

/* ------------------------------------------------ */
/* REMOVE EXTRA GAPS */
/* ------------------------------------------------ */

.element-container {

    margin-bottom: 0.12rem !important;
}

/* ------------------------------------------------ */
/* MOBILE */
/* ------------------------------------------------ */

@media (max-width: 900px) {

    h1 {

        font-size: 2.8rem !important;
    }

    .hero-subtitle {

        font-size: 1.15rem !important;
    }

    .stTextArea textarea {

        min-height: 120px !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ------------------------------------------------
# HEADER
# ------------------------------------------------

st.markdown("""
<div class="badge">
🧠 ACCESSIBILITY TOOL
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1>
CalmText.<span class="ai-green">AI</span> Accessibility Rewriter
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-subtitle">
Turn complex text into calm, clear language.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="green-info">
ADHD-friendly • Dyslexia-friendly • Cognitive accessibility
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------
# TEXTAREA
# ------------------------------------------------

st.markdown("""
<div class="section-label">
Paste difficult or overwhelming text
</div>
""", unsafe_allow_html=True)

text = st.text_area(
    "",
    placeholder="Paste text here — legal docs, medical info, emails, anything overwhelming..."
)

st.components.v1.html(
    """
    <script>

    const textarea = window.parent.document.querySelector('textarea');
    

    function autoResize() {

    if (!textarea) return;

    // AUTO EXPAND TEXTAREA
    textarea.style.height = "auto";
    textarea.style.height = textarea.scrollHeight + "px";

    // ONLY SCROLL IF BUTTON IS BELOW VIEWPORT
    setTimeout(() => {

        const buttons = window.parent.document.querySelectorAll('button');

        const transformButton = Array.from(buttons).find(
            btn => btn.innerText.includes('Transform')
        );

        if (!transformButton) return;

        const rect = transformButton.getBoundingClientRect();

        const viewportHeight = window.innerHeight;

        // button below screen
        if (rect.bottom > viewportHeight - 40) {

            transformButton.scrollIntoView({
                behavior: "smooth",
                block: "center"
            });
        }

    }, 120);
}

    // INIT
    setTimeout(() => {

        autoResize();

        textarea.addEventListener("input", autoResize);

    }, 120);

    </script>
    """,
    height=0
)


st.caption(
    "Text is only used for the transformation and never stored."
)

# ------------------------------------------------
# ACCESSIBILITY MODES
# ------------------------------------------------

st.markdown("""
<div class="mode-title">
Select reading support
</div>
""", unsafe_allow_html=True)

cols = st.columns(5, gap="small")

for i, mode_name in enumerate(MODES):

    with cols[i]:

        button_type = "secondary"

        if st.session_state.mode == mode_name:
            button_type = "primary"

        if st.button(
            mode_name,
            key=mode_name,
            use_container_width=True,
            type=button_type
        ):
            st.session_state.mode = mode_name
            st.rerun()

# ------------------------------------------------
# TRANSFORM BUTTON
# ------------------------------------------------

spacer, button_col = st.columns([4.2, 1.8])

with button_col:

    st.markdown(
        '<div class="transform-cta">',
        unsafe_allow_html=True
    )

    transform = st.button(
        "Transform Text      →",
        key="transform_button",
        disabled=(text.strip() == ""),
        use_container_width=True,
        type="primary"
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

# ------------------------------------------------
# AI TRANSFORMATION
# ------------------------------------------------

if transform:

    prompt = f"""

You are CalmText AI.

Your task is to rewrite text to reduce cognitive overload.

GENERAL RULES:

- Preserve ALL meaning.
- Do not remove important information.
- Keep the same language.
- Never invent facts.
- Keep formatting clean and readable.
- Reduce cognitive overload.
- Prefer clarity over sophistication.
- Return ONLY the transformed text.
- Do NOT add introductions.
- Do NOT explain what you changed.
- Do NOT say "Here is the rewritten version".
- Do NOT add titles or commentary.
- Start directly with the rewritten text.
- Bullet points are allowed ONLY in Bullet summary mode.
- In all Bullet mode, ALWAYS use bullets.
- If using bullet points, ALWAYS use proper Unicode bullet points (•).
- NEVER use hyphens (-) as bullets.
- ALWAYS put each bullet on a new line.
- Ensure formatting is easy to scan and WCAG 2.1 friendly.


MODE-SPECIFIC RULES:
{MODE_INSTRUCTIONS[st.session_state.mode]}

TEXT TO TRANSFORM:
{text}

"""

    with st.spinner("Transforming into accessible text..."):

        try:

            response = ollama.chat(
                model="gemma3:4b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            transformed_text = response["message"]["content"]

            safe_original = html.escape(text)
            safe_transformed = html.escape(transformed_text)

            st.markdown("---")

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    '<div class="result-title">Original Text</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="result-box">{safe_original}</div>',
                    unsafe_allow_html=True
                )

            with col2:

                st.markdown(
                    '<div class="result-title">Accessible Version</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="result-box {"bullet-mode" if st.session_state.mode == "Bullet summary" else ""}">{safe_transformed}</div>',
                    unsafe_allow_html=True
                )

                # SMOOTH SCROLL

                st.components.v1.html(
                    """
                    <script>

                    setTimeout(() => {

                        const results = window.parent.document.querySelectorAll('.result-box');

                        if (results.length > 0) {

                            results[results.length - 1].scrollIntoView({
                                behavior: 'smooth',
                                block: 'start'
                            });
                        }

                    }, 350);

                    </script>
                    """,
                    height=0
                )

        except Exception as e:

            st.error("Could not transform text right now.")
            st.exception(e)

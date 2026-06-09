import streamlit as st
from youtube_video_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎬",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
}

.stApp { background: #0b0b0d; }
#MainMenu, footer, header { visibility: hidden; }

.block-container {
    padding-top: 4rem !important;
    padding-bottom: 5rem !important;
    max-width: 660px !important;
}

/* ── Kill ALL default Streamlit element spacing ── */
.element-container { margin-bottom: 0 !important; }
.stMarkdown { margin-bottom: 0 !important; }

/* ── Hero section ── */
.hero-wrap {
    margin-bottom: 2.75rem;
}

.live-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(226,75,74,0.08);
    border: 1px solid rgba(226,75,74,0.18);
    border-radius: 100px;
    padding: 4px 12px 4px 8px;
    font-size: 11.5px;
    font-weight: 500;
    letter-spacing: 0.04em;
    color: #c97c7b;
    margin-bottom: 1.5rem;
}

.live-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #E24B4A;
    animation: livepulse 2s ease-in-out infinite;
}

@keyframes livepulse {
    0%,100% { opacity:1; box-shadow: 0 0 0 0 rgba(226,75,74,0.4); }
    50%      { opacity:0.5; box-shadow: 0 0 0 4px rgba(226,75,74,0); }
}

.hero-title {
    font-size: 2.75rem;
    font-weight: 700;
    letter-spacing: -0.045em;
    line-height: 1.08;
    color: #eeecea;
    margin: 0 0 0.75rem;
}

.hero-title em {
    font-style: italic;
    font-weight: 300;
    color: #E24B4A;
}

.hero-sub {
    font-size: 15px;
    font-weight: 400;
    color: #4e4d4a;
    line-height: 1.65;
    margin: 0;
    max-width: 500px;
}

/* ── Capability tags ── */
.caps-row {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin: 1.75rem 0 2.5rem;
}

.cap-tag {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #131315;
    border: 1px solid #1f1f22;
    border-radius: 6px;
    padding: 5px 11px;
    font-size: 12px;
    font-weight: 500;
    color: #555451;
    letter-spacing: 0.01em;
}

.cap-tag svg {
    width: 12px; height: 12px;
    opacity: 0.5;
}

/* ── Input section ── */
.input-section {
    background: #111113;
    border: 1px solid #1e1e21;
    border-radius: 14px;
    padding: 1.25rem 1.25rem 0.25rem;
    margin-bottom: 0.75rem;
}

.input-eyebrow {
    font-size: 10.5px;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #333331;
    margin-bottom: 0.6rem;
}

/* ── Input field ── */
.stTextInput > div > div > input {
    background: #0b0b0d !important;
    border: 1px solid #1e1e22 !important;
    border-radius: 9px !important;
    color: #eeecea !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 13.5px !important;
    padding: 11px 14px !important;
    height: auto !important;
    caret-color: #E24B4A !important;
    transition: border-color 0.2s !important;
}

.stTextInput > div > div > input:focus {
    border-color: rgba(226,75,74,0.35) !important;
    box-shadow: 0 0 0 3px rgba(226,75,74,0.06) !important;
    outline: none !important;
}

.stTextInput > div > div > input::placeholder { color: #2e2e30 !important; }
.stTextInput > label { display: none !important; }
.stTextInput { padding-bottom: 0 !important; }
.stTextInput > div { margin-bottom: 0 !important; }

/* ── Analyze button ── */
.stButton { margin-top: 0.65rem; }

.stButton > button {
    width: 100% !important;
    background: #E24B4A !important;
    color: #fff !important;
    border: none !important;
    border-radius: 9px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    padding: 11px 20px !important;
    height: auto !important;
    letter-spacing: 0.02em !important;
    transition: all 0.15s ease !important;
    cursor: pointer !important;
}

.stButton > button:hover {
    background: #cc3f3e !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: scale(0.99) translateY(0) !important;
}

/* ── Divider ── */
.sep {
    border: none;
    border-top: 1px solid #141416;
    margin: 2rem 0 1.75rem;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: #E24B4A !important; }

/* ── Analyzing card ── */
.analyzing-wrap {
    background: #111113;
    border: 1px solid rgba(226,75,74,0.14);
    border-radius: 12px;
    padding: 1.5rem 1.5rem 1.25rem;
    margin-top: 1rem;
}

.an-title {
    font-size: 13px;
    font-weight: 500;
    color: #888680;
    margin: 0 0 1rem;
}

.an-step {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 12.5px;
    color: #333331;
    padding: 5px 0;
    border-bottom: 1px solid #16161a;
}

.an-step:last-child { border-bottom: none; }

.an-step.done { color: #555451; }

.an-dot {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: #2a2a2c;
    flex-shrink: 0;
}

.an-dot.active {
    background: #E24B4A;
    animation: livepulse 1.4s ease-in-out infinite;
}

.an-dot.done { background: #1D9E75; }

/* ── Result section ── */
.result-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1rem;
}

.result-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #333331;
}

.result-ok {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: rgba(29,158,117,0.08);
    border: 1px solid rgba(29,158,117,0.18);
    border-radius: 100px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 600;
    color: #1D9E75;
    letter-spacing: 0.04em;
}

.result-ok-dot {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: #1D9E75;
}

/* ── Result body ── */
.result-card {
    background: #111113;
    border: 1px solid #1a1a1d;
    border-radius: 12px;
    padding: 1.5rem 1.75rem;
}

[data-testid="stMarkdownContainer"] .result-card p,
[data-testid="stMarkdownContainer"] .result-card li {
    color: #888680;
    font-size: 14px;
    line-height: 1.8;
}

[data-testid="stMarkdownContainer"] .result-card h2 {
    font-size: 16px !important;
    font-weight: 600;
    color: #eeecea;
    letter-spacing: -0.02em;
    margin: 1.25rem 0 0.4rem;
    padding: 0;
}

[data-testid="stMarkdownContainer"] .result-card h3 {
    font-size: 14px !important;
    font-weight: 600;
    color: #c8c7c4;
    margin: 1rem 0 0.3rem;
}

[data-testid="stMarkdownContainer"] .result-card strong {
    color: #c8c7c4;
    font-weight: 600;
}

[data-testid="stMarkdownContainer"] .result-card code {
    background: rgba(255,255,255,0.05);
    border-radius: 4px;
    padding: 2px 6px;
    font-size: 12px;
    color: #EF9F27;
}

[data-testid="stMarkdownContainer"] .result-card blockquote {
    border-left: 2px solid #E24B4A;
    padding-left: 1rem;
    margin: 0.75rem 0;
    border-radius: 0;
    color: #555451;
    font-style: italic;
}

/* ── Error banner ── */
.err-banner {
    background: rgba(226,75,74,0.05);
    border: 1px solid rgba(226,75,74,0.15);
    border-radius: 9px;
    padding: 11px 15px;
    font-size: 13px;
    color: #a05554;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

# ── Hero ──
st.markdown("""
<div class="hero-wrap">
  <div class="live-pill"><span class="live-dot"></span>AI-powered · Instant analysis</div>
  <h1 class="hero-title">YouTube <em>Analyzer</em></h1>
  <p class="hero-sub">Paste any video URL and get a deep AI-generated breakdown — topics, key moments, sentiment, and more.</p>
  <div class="caps-row">
    <span class="cap-tag">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
      Instant summary
    </span>
    <span class="cap-tag">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
      Key topics
    </span>
    <span class="cap-tag">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
      Sentiment
    </span>
    <span class="cap-tag">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
      Quotes & timestamps
    </span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Input section ──
st.markdown('<div class="input-section"><div class="input-eyebrow">Video URL</div>', unsafe_allow_html=True)

video_url = st.text_input(
    label="url",
    placeholder="https://www.youtube.com/watch?v=...",
    label_visibility="hidden"
)

st.markdown('</div>', unsafe_allow_html=True)

button = st.button("Analyze video →")

st.markdown('<hr class="sep">', unsafe_allow_html=True)

# ── Result ──
if video_url and button:
    with st.spinner(""):
        st.markdown("""
        <div class="analyzing-wrap">
          <p class="an-title">Analyzing your video...</p>
          <div class="an-step"><span class="an-dot done"></span>Fetching video metadata</div>
          <div class="an-step"><span class="an-dot active"></span>Transcribing audio content</div>
          <div class="an-step"><span class="an-dot active"></span>Running AI analysis</div>
          <div class="an-step"><span class="an-dot"></span>Generating full report</div>
        </div>
        """, unsafe_allow_html=True)
        response = agent.run(f"Analyze this video: {video_url}")

    st.markdown("""
    <div class="result-meta">
      <span class="result-label">Analysis report</span>
      <span class="result-ok"><span class="result-ok-dot"></span>Complete</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.markdown(response.content)
    st.markdown('</div>', unsafe_allow_html=True)

elif not video_url and button:
    st.markdown('<div class="err-banner">Please enter a YouTube URL before analyzing.</div>', unsafe_allow_html=True)
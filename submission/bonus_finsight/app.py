"""
FinSight — Streamlit UI.

Run with:  streamlit run app.py
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from chatbot import ChatResponse, FinSightEngine
from data import DATASET, METRIC_DISPLAY, available_years


# ---------------------------------------------------------------------------
# Page config + theme
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="FinSight — AI Financial Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .main .block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1100px; }
    .stChatMessage { background-color: rgba(255,255,255,0.02); border-radius: 12px; }
    .source-badge {
        display: inline-block; padding: 2px 8px; margin: 2px 4px 2px 0;
        border-radius: 10px; font-size: 0.72rem;
        background: rgba(100, 181, 246, 0.12); color: #64b5f6;
        border: 1px solid rgba(100, 181, 246, 0.25);
    }
    .confidence-high { color: #66bb6a; font-weight: 600; }
    .confidence-mid  { color: #ffa726; font-weight: 600; }
    .confidence-low  { color: #ef5350; font-weight: 600; }
    .hero-title { font-size: 2.1rem; font-weight: 700; margin-bottom: 0.2rem; }
    .hero-sub { color: rgba(255,255,255,0.6); margin-bottom: 1.5rem; }
    div[data-testid="stMetricValue"] { font-size: 1.3rem; }
    .suggestion-chip { display: inline-block; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------

if "engine" not in st.session_state:
    st.session_state.engine = FinSightEngine()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ---------------------------------------------------------------------------
# Sidebar — dataset transparency + suggested prompts
# ---------------------------------------------------------------------------

with st.sidebar:
    st.markdown("### 📊 FinSight")
    st.caption("Grounded financial analyst — Microsoft, Apple, Tesla (FY2021–2023)")

    st.markdown("---")
    st.markdown("#### 🗂 Loaded data")
    st.caption(
        f"**{len(DATASET)}** records • "
        f"FY{min(available_years())}–FY{max(available_years())} • "
        f"Source: SEC EDGAR 10-K filings"
    )

    with st.expander("View raw dataset"):
        df = pd.DataFrame([
            {
                "Company": r.company,
                "FY": r.fiscal_year,
                "Revenue ($B)": round(r.total_revenue / 1000, 1),
                "Net Income ($B)": round(r.net_income / 1000, 1),
                "Assets ($B)": round(r.total_assets / 1000, 1),
                "Liabilities ($B)": round(r.total_liabilities / 1000, 1),
                "OCF ($B)": round(r.cash_from_operations / 1000, 1),
            }
            for r in DATASET
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("#### 💡 Try asking")
    suggested = [
        "Which company had the highest revenue growth?",
        "Compare net margins across all three",
        "Summarise Tesla's financial health",
        "How has Apple's cash flow evolved since 2021?",
        "What was Microsoft's debt-to-equity in 2023?",
        "Rank the companies by return on assets",
    ]
    for i, s in enumerate(suggested):
        if st.button(s, key=f"sug_{i}", use_container_width=True):
            st.session_state.pending_prompt = s
            st.rerun()

    st.markdown("---")
    if st.button("🔄 Reset conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.engine = FinSightEngine()
        st.rerun()

    st.markdown("---")
    st.caption(
        "**Architecture**: Intent parser → deterministic computation → "
        "grounded narrative. No LLM hallucination — every number is computed "
        "from the dataset."
    )


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------

st.markdown('<div class="hero-title">📊 FinSight</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">A grounded AI financial analyst for 10-K data. '
    'Every answer is computed from SEC filings — no guessing, no hallucination.</div>',
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------

def confidence_badge(conf: float) -> str:
    if conf >= 0.8:
        return f'<span class="confidence-high">● High confidence ({conf:.0%})</span>'
    if conf >= 0.5:
        return f'<span class="confidence-mid">● Moderate confidence ({conf:.0%})</span>'
    return f'<span class="confidence-low">● Low confidence ({conf:.0%})</span>'


def render_chart(spec: dict) -> None:
    if not spec:
        return
    if spec["kind"] == "line":
        df = pd.DataFrame(spec["series"], index=spec["x"])
        st.caption(f"📈 {spec['title']}")
        st.line_chart(df, height=260)
    elif spec["kind"] == "bar":
        df = pd.DataFrame(
            {"value": list(spec["values"].values())},
            index=list(spec["values"].keys()),
        )
        st.caption(f"📊 {spec['title']}")
        st.bar_chart(df, height=260)


def render_response(response: ChatResponse, msg_idx: int = None) -> None:
    # Main answer
    st.markdown(response.answer)

    # Chart + plain-English narration
    if response.chart_spec:
        render_chart(response.chart_spec)
        if response.chart_narration:
            st.markdown(response.chart_narration)

    # Jargon-buster block (collapsible so it doesn't clutter)
    if response.explainer:
        with st.expander("💡 Not sure what this metric means?", expanded=False):
            st.markdown(response.explainer)

    # Confidence + sources row
    meta_cols = st.columns([2, 3])
    with meta_cols[0]:
        st.markdown(confidence_badge(response.confidence), unsafe_allow_html=True)
    with meta_cols[1]:
        if response.sources:
            unique_sources = list(dict.fromkeys(response.sources))
            badges = "".join(
                f'<span class="source-badge">📄 {s}</span>' for s in unique_sources
            )
            st.markdown(badges, unsafe_allow_html=True)

    # Contextual follow-up suggestions (clickable chips)
    if response.suggestions and msg_idx is not None:
        st.markdown("**You might also want to ask:**")
        cols = st.columns(len(response.suggestions))
        for i, (col, suggestion) in enumerate(zip(cols, response.suggestions)):
            with col:
                if st.button(
                    suggestion,
                    key=f"followup_{msg_idx}_{i}",
                    use_container_width=True,
                ):
                    st.session_state.pending_prompt = suggestion
                    st.rerun()


# ---------------------------------------------------------------------------
# Chat history
# ---------------------------------------------------------------------------

if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(
            "👋 Hi — I'm **FinSight**. I analyse 10-K data for Microsoft, Apple, "
            "and Tesla across FY2021–2023. Ask me about revenue, margins, growth, "
            "leverage, cash flow, or request a full company summary. I'll compute "
            "every answer from the actual filings and cite my sources."
        )

for i, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        if msg["role"] == "user":
            st.markdown(msg["content"])
        else:
            render_response(msg["response"], msg_idx=i)


# ---------------------------------------------------------------------------
# Input handling
# ---------------------------------------------------------------------------

prompt = st.chat_input("Ask about revenue, margins, growth, leverage, cash flow…")

# Handle button-triggered prompts from the sidebar
if st.session_state.pending_prompt and not prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analysing…"):
            response = st.session_state.engine.answer(prompt)
        # Index for this new message will be len(messages) (before append)
        render_response(response, msg_idx=len(st.session_state.messages))

    st.session_state.messages.append({"role": "assistant", "response": response})

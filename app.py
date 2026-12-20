import html
import os
import re
import streamlit as st

from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarizer import summarize, generate_title
from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions,
)
from core.rag_engine import build_rag_chain, load_rag_chain, ask_question
from core.vector_store import CHROMA_DIR
from ui_styles import inject_styles, render_hero


st.set_page_config(
    page_title="AuraNote — AI Video Assistant",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_styles()

# Initialize session state
defaults = {
    "processed": False,
    "title": "",
    "summary": "",
    "action_items": "",
    "decisions": "",
    "questions": "",
    "transcript": "",
    "rag_chain": None,
    "chat_history": [],
    "meta": {},
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val


def build_markdown_report() -> str:
    return (
        f"# {st.session_state.title}\n\n"
        f"## Executive Summary\n{st.session_state.summary}\n\n"
        f"## Action Items\n{st.session_state.action_items}\n\n"
        f"## Key Decisions\n{st.session_state.decisions}\n\n"
        f"## Open Questions\n{st.session_state.questions}\n\n"
        f"---\n## Full Transcript\n{st.session_state.transcript}\n"
    )


def reset_session():
    for key, val in defaults.items():
        st.session_state[key] = val if not isinstance(val, (list, dict)) else type(val)()


def run_pipeline(source: str, language: str):
    with st.status("✨ Processing your media...", expanded=True) as status:
        st.write("🎧 **Step 1/5** — Extracting and chunking audio...")
        chunks = process_input(source)

        engine = "Sarvam AI (Hinglish → EN)" if language == "hinglish" else "Whisper (English)"
        st.write(f"🎙️ **Step 2/5** — Transcribing {len(chunks)} chunk(s) with {engine}...")
        transcript = transcribe_all(chunks, language=language)

        st.write("📝 **Step 3/5** — Generating title and executive summary...")
        title = generate_title(transcript)
        summary = summarize(transcript)

        st.write("🎯 **Step 4/5** — Extracting action items, decisions, and open questions...")
        action_items = extract_action_items(transcript)
        decisions = extract_key_decisions(transcript)
        questions = extract_questions(transcript)

        st.write("🧠 **Step 5/5** — Indexing transcript into Chroma vector store...")
        rag_chain = build_rag_chain(transcript)

        status.update(label="✨ Analysis complete!", state="complete", expanded=False)

    word_count = len(transcript.split())
    st.session_state.update(
        {
            "processed": True,
            "title": title.strip().strip('"'),
            "summary": summary,
            "action_items": action_items,
            "decisions": decisions,
            "questions": questions,
            "transcript": transcript,
            "rag_chain": rag_chain,
            "chat_history": [],
            "meta": {
                "words": word_count,
                "read_mins": max(1, round(word_count / 200)),
                "chunks": len(chunks),
                "engine": "Sarvam AI" if language == "hinglish" else "Whisper",
            },
        }
    )


def handle_rag_question(prompt: str):
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    with st.spinner("Searching transcript..."):
        answer = ask_question(st.session_state.rag_chain, prompt)
    st.session_state.chat_history.append({"role": "assistant", "content": answer})


# ── HERO ──────────────────────────────────────────────────────────────────────
render_hero()

# ── INPUT STUDIO ──────────────────────────────────────────────────────────────
if not st.session_state.processed:
    _, center, _ = st.columns([1, 2.4, 1])

    with center:
        with st.container(border=True):
            c1, c2 = st.columns(2)
            with c1:
                source_mode = st.segmented_control(
                    "Input Source",
                    options=["YouTube URL", "Upload File"],
                    default="YouTube URL",
                    width="stretch",
                )
            with c2:
                lang_choice = st.segmented_control(
                    "Audio Language",
                    options=["English", "Hinglish"],
                    default="English",
                    width="stretch",
                )

            language = "hinglish" if lang_choice == "Hinglish" else "english"
            source_value = None

            if source_mode == "YouTube URL":
                url = st.text_input(
                    "Paste a YouTube link",
                    placeholder="https://www.youtube.com/watch?v=...",
                )
                if url.strip():
                    source_value = url.strip()
                    if "youtube.com" in source_value or "youtu.be" in source_value:
                        st.video(source_value)
            else:
                uploaded = st.file_uploader(
                    "Drop an audio or video file",
                    type=["mp4", "mov", "mkv", "mp3", "wav", "m4a"],
                )
                if uploaded is not None:
                    os.makedirs("uploads", exist_ok=True)
                    saved_path = os.path.join("uploads", uploaded.name)
                    with open(saved_path, "wb") as f:
                        f.write(uploaded.getbuffer())
                    source_value = saved_path

            st.write("")
            btn_col1, btn_col2 = st.columns([2, 1])

            with btn_col1:
                analyze_clicked = st.button(
                    "✨ Analyze & Generate Notes",
                    type="primary",
                    width="stretch",
                    disabled=not bool(source_value),
                )

            with btn_col2:
                has_saved_db = os.path.exists(CHROMA_DIR) and bool(os.listdir(CHROMA_DIR))
                load_prev = st.button(
                    "Load Last DB",
                    type="secondary",
                    width="stretch",
                    disabled=not has_saved_db,
                    help="Chat with your previously indexed Chroma vector store",
                )

            if analyze_clicked and source_value:
                try:
                    run_pipeline(source_value, language)
                    st.rerun()
                except Exception as e:
                    st.error(f"Something went wrong during processing: {e}")

            if load_prev:
                st.session_state.rag_chain = load_rag_chain()
                st.session_state.processed = True
                st.session_state.title = "Previously Indexed Session"
                st.session_state.summary = "Loaded existing Chroma vector store. Jump to **Ask the Video** to query it."
                st.session_state.action_items = "Run a new analysis to extract action items."
                st.session_state.decisions = "Run a new analysis to extract key decisions."
                st.session_state.questions = "Run a new analysis to extract open questions."
                st.session_state.transcript = ""
                st.session_state.meta = {"words": "—", "read_mins": "—", "chunks": "—", "engine": "Chroma DB"}
                st.rerun()

# ── RESULTS WORKSPACE ─────────────────────────────────────────────────────────
else:
    # Top Action Bar
    top_l, top_r1, top_r2 = st.columns([3, 1.1, 0.9])
    with top_l:
        st.markdown(
            f"""
            <div class="meeting-banner">
                <span class="insight-badge badge-violet">✨ AI-Generated Brief</span>
                <h2>{html.escape(st.session_state.title)}</h2>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_r1:
        st.write("")
        st.download_button(
            "⬇ Export Notes (.md)",
            data=build_markdown_report(),
            file_name="auranote_summary.md",
            mime="text/markdown",
            width="stretch",
        )
    with top_r2:
        st.write("")
        if st.button("＋ New Video", type="secondary", width="stretch"):
            reset_session()
            st.rerun()

    # Bento Metrics Row
    meta = st.session_state.meta
    m1, m2, m3, m4 = st.columns(4)
    stats = [
        ("Transcript Words", f"{meta.get('words', '—'):,}" if isinstance(meta.get("words"), int) else "—"),
        ("Est. Read Time", f"{meta.get('read_mins', '—')} min" if isinstance(meta.get("read_mins"), int) else "—"),
        ("Audio Chunks", str(meta.get("chunks", "—"))),
        ("STT Engine", str(meta.get("engine", "—"))),
    ]
    for col, (label, value) in zip([m1, m2, m3, m4], stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{label}</div>
                    <div class="stat-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")

    # Main Workspace Tabs
    tab_summary, tab_insights, tab_chat, tab_transcript = st.tabs(
        ["✨ Summary", "🎯 Insights", "💬 Ask the Video", "📜 Transcript"]
    )

    with tab_summary:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<span class="insight-badge badge-violet">Executive Summary</span>', unsafe_allow_html=True)
        st.markdown(st.session_state.summary)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab_insights:
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<span class="insight-badge badge-violet">Action Items</span>', unsafe_allow_html=True)
            st.markdown(st.session_state.action_items)
            st.markdown("</div>", unsafe_allow_html=True)

        with col_b:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<span class="insight-badge badge-rose">Key Decisions</span>', unsafe_allow_html=True)
            st.markdown(st.session_state.decisions)
            st.markdown("</div>", unsafe_allow_html=True)

        with col_c:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<span class="insight-badge badge-mint">Open Questions</span>', unsafe_allow_html=True)
            st.markdown(st.session_state.questions)
            st.markdown("</div>", unsafe_allow_html=True)

    with tab_chat:
        st.markdown("**Quick prompts** — click to ask the transcript:")
        q_cols = st.columns(3)
        quick_prompts = [
            "What were the top 3 takeaways?",
            "Who owns the main action items?",
            "Were any deadlines or risks mentioned?",
        ]
        for col, qp in zip(q_cols, quick_prompts):
            with col:
                if st.button(qp, key=f"qp_{qp}", width="stretch"):
                    handle_rag_question(qp)
                    st.rerun()

        st.write("")
        for msg in st.session_state.chat_history:
            avatar = "✨" if msg["role"] == "assistant" else "👤"
            with st.chat_message(msg["role"], avatar=avatar):
                st.markdown(msg["content"])

        if user_q := st.chat_input("Ask anything about the video or meeting..."):
            handle_rag_question(user_q)
            st.rerun()

    with tab_transcript:
        if not st.session_state.transcript:
            st.info("No transcript text loaded for this session.")
        else:
            s_col, d_col = st.columns([3, 1])
            with s_col:
                query = st.text_input("Search transcript", placeholder="Type a keyword to highlight...")
            with d_col:
                st.write("")
                st.download_button(
                    "⬇ Download .txt",
                    data=st.session_state.transcript,
                    file_name="transcript.txt",
                    mime="text/plain",
                    width="stretch",
                )

            safe_text = html.escape(st.session_state.transcript)
            if query.strip():
                pattern = re.compile(re.escape(query.strip()), re.IGNORECASE)
                safe_text = pattern.sub(lambda m: f"<mark>{m.group(0)}</mark>", safe_text)

            st.markdown(
                f'<div class="glass-card"><div class="transcript-box">{safe_text}</div></div>',
                unsafe_allow_html=True,
            )

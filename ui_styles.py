import streamlit as st


def inject_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Syne:wght@700;800&display=swap');

        :root {
            --bg: #080514;
            --ink: #FFFFFF;
            --muted: #CFC6EC;
            --glass: rgba(15, 11, 32, 0.66);
            --glass-border: rgba(255, 255, 255, 0.16);
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            color: var(--ink);
        }

        .stApp {
            background-color: var(--bg);
            overflow-x: hidden;
        }

        /* ── WILD CINEMATIC ANIMATED BACKGROUND ── */
        .cinema-bg {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            overflow: hidden;
            background: radial-gradient(circle at 50% 0%, #1C0D3F 0%, #080514 75%);
        }

        /* Moving Neon Perspective Grid */
        .cyber-grid {
            position: absolute;
            inset: -50%;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.05) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.05) 1px, transparent 1px);
            background-size: 46px 46px;
            transform: perspective(600px) rotateX(55deg);
            animation: gridScroll 12s linear infinite;
            mask-image: radial-gradient(circle at center, rgba(0,0,0,0.85) 0%, transparent 72%);
            -webkit-mask-image: radial-gradient(circle at center, rgba(0,0,0,0.85) 0%, transparent 72%);
        }

        /* 5 Hyper-Vibrant Drifting Plasma Blobs */
        .blob {
            position: absolute;
            border-radius: 50%;
            filter: blur(95px);
            opacity: 0.62;
            mix-blend-mode: screen;
            will-change: transform;
        }

        .blob-1 {
            width: 520px; height: 520px;
            background: radial-gradient(circle, #FF2E93 0%, transparent 70%);
            top: -120px; left: -100px;
            animation: wildFloat1 11s ease-in-out infinite alternate;
        }
        .blob-2 {
            width: 500px; height: 500px;
            background: radial-gradient(circle, #00F0FF 0%, transparent 70%);
            top: 5%; right: -120px;
            animation: wildFloat2 13s ease-in-out infinite alternate;
        }
        .blob-3 {
            width: 480px; height: 480px;
            background: radial-gradient(circle, #FFE600 0%, transparent 70%);
            bottom: -140px; left: 18%;
            opacity: 0.42;
            animation: wildFloat3 14s ease-in-out infinite alternate;
        }
        .blob-4 {
            width: 460px; height: 460px;
            background: radial-gradient(circle, #8B5CF6 0%, transparent 70%);
            top: 38%; left: 38%;
            animation: wildFloat1 16s ease-in-out infinite alternate-reverse;
        }
        .blob-5 {
            width: 420px; height: 420px;
            background: radial-gradient(circle, #FF6B00 0%, transparent 70%);
            bottom: -80px; right: 8%;
            opacity: 0.50;
            animation: wildFloat2 12s ease-in-out infinite alternate-reverse;
        }

        @keyframes gridScroll {
            0%   { background-position: 0 0; }
            100% { background-position: 0 46px; }
        }
        @keyframes wildFloat1 {
            0%   { transform: translate(0px, 0px) scale(1) rotate(0deg); }
            100% { transform: translate(120px, 85px) scale(1.22) rotate(25deg); }
        }
        @keyframes wildFloat2 {
            0%   { transform: translate(0px, 0px) scale(1.05); }
            100% { transform: translate(-110px, 95px) scale(1.2); }
        }
        @keyframes wildFloat3 {
            0%   { transform: translate(0px, 0px) scale(1); }
            100% { transform: translate(90px, -90px) scale(1.25); }
        }
        @keyframes fadePop {
            0%   { opacity: 0; transform: translateY(20px) scale(0.97); }
            100% { opacity: 1; transform: translateY(0) scale(1); }
        }
        @keyframes wave {
            0%, 100% { transform: scaleY(0.28); }
            50%      { transform: scaleY(1.1); }
        }
        @keyframes rainbowFlow {
            0%   { background-position: 0% 50%; }
            50%  { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Content Layer */
        .block-container {
            position: relative;
            z-index: 1;
            max-width: 1100px;
            padding-top: 2rem !important;
            padding-bottom: 4.5rem !important;
        }

        #MainMenu, footer, header[data-testid="stHeader"] {
            background: transparent !important;
            visibility: hidden;
        }

        /* ── HERO ── */
        .hero-wrap {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding: 1rem 0 2.3rem 0;
            animation: fadePop 0.7s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        .brand-pill {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            padding: 8px 18px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.10);
            border: 1.5px solid rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(16px);
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            font-weight: 600;
            color: #FFFFFF;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 1.35rem;
            box-shadow: 0 0 28px rgba(255, 46, 147, 0.35), 0 0 18px rgba(0, 240, 255, 0.25);
            transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        .brand-pill:hover {
            transform: scale(1.07) rotate(-1.5deg);
        }

        .waveform {
            display: inline-flex;
            align-items: center;
            gap: 3px;
            height: 15px;
        }

        .waveform span {
            display: block;
            width: 3.5px;
            height: 100%;
            border-radius: 4px;
            animation: wave 0.85s ease-in-out infinite;
        }
        .waveform span:nth-child(1) { background: #00F0FF; }
        .waveform span:nth-child(2) { background: #FF2E93; animation-delay: 0.12s; }
        .waveform span:nth-child(3) { background: #FFE600; animation-delay: 0.24s; }
        .waveform span:nth-child(4) { background: #A3FF12; animation-delay: 0.36s; }

        .hero-title {
            font-family: 'Syne', sans-serif;
            font-size: clamp(2.5rem, 5.4vw, 4.2rem);
            font-weight: 800;
            line-height: 1.06;
            letter-spacing: -0.03em;
            color: #FFFFFF;
            margin: 0;
            max-width: 860px;
            text-shadow: 0 10px 35px rgba(0, 0, 0, 0.45);
        }

        .hero-serif {
            font-family: 'Instrument Serif', serif;
            font-style: italic;
            font-weight: 400;
            font-size: 1.2em;
            background: linear-gradient(90deg, #00F0FF, #A3FF12, #FFE600, #FF2E93, #8B5CF6, #00F0FF);
            background-size: 300% 300%;
            animation: rainbowFlow 4.5s ease infinite;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            padding: 0 6px;
        }

        .hero-sub {
            color: var(--muted);
            font-size: 1.06rem;
            max-width: 590px;
            margin: 1rem auto 1.45rem auto;
            line-height: 1.65;
        }

        /* Playful Candy Tech Chips */
        .tech-chips {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 10px;
        }

        .chip {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.74rem;
            font-weight: 600;
            color: #FFFFFF;
            background: rgba(255, 255, 255, 0.08);
            border: 1.5px solid rgba(255, 255, 255, 0.18);
            padding: 6px 14px;
            border-radius: 999px;
            backdrop-filter: blur(12px);
            transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        .chip:nth-child(1):hover { border-color: #00F0FF; box-shadow: 0 0 18px rgba(0,240,255,0.45); transform: translateY(-4px) rotate(-2deg); }
        .chip:nth-child(2):hover { border-color: #FF2E93; box-shadow: 0 0 18px rgba(255,46,147,0.45); transform: translateY(-4px) rotate(2deg); }
        .chip:nth-child(3):hover { border-color: #FFE600; box-shadow: 0 0 18px rgba(255,230,0,0.45); transform: translateY(-4px) rotate(-2deg); }
        .chip:nth-child(4):hover { border-color: #A3FF12; box-shadow: 0 0 18px rgba(163,255,18,0.45); transform: translateY(-4px) rotate(2deg); }

        /* ── FROSTED NEON GLASS CARDS ── */
        .glass-card,
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--glass) !important;
            backdrop-filter: blur(24px) saturate(160%) !important;
            -webkit-backdrop-filter: blur(24px) saturate(160%) !important;
            border: 1.5px solid var(--glass-border) !important;
            border-radius: 26px !important;
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.15) !important;
            transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        .glass-card {
            padding: 1.65rem 1.85rem;
            animation: fadePop 0.55s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            padding: 0.85rem 1rem !important;
        }

        .glass-card:hover {
            border-color: rgba(0, 240, 255, 0.5) !important;
            transform: translateY(-4px);
            box-shadow: 0 28px 65px rgba(255, 46, 147, 0.22) !important;
        }

        /* Bouncy Bento Stat Cards */
        .stat-card {
            background: rgba(255, 255, 255, 0.07);
            backdrop-filter: blur(18px);
            border: 1.5px solid rgba(255, 255, 255, 0.14);
            border-radius: 20px;
            padding: 1.1rem 1.3rem;
            transition: all 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        .stat-card:hover {
            transform: translateY(-5px) scale(1.02);
            border-color: #FF2E93;
            box-shadow: 0 12px 30px rgba(255, 46, 147, 0.28);
        }

        .stat-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.68rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.09em;
            color: var(--muted);
            margin-bottom: 6px;
        }

        .stat-value {
            font-family: 'Syne', sans-serif;
            font-size: 1.5rem;
            font-weight: 800;
            color: #FFFFFF;
        }

        /* Meeting Banner */
        .meeting-banner {
            background: linear-gradient(120deg, rgba(255, 46, 147, 0.24), rgba(139, 92, 246, 0.24), rgba(0, 240, 255, 0.20));
            background-size: 200% 200%;
            animation: rainbowFlow 7s ease infinite, fadePop 0.5s ease-out;
            border: 1.5px solid rgba(255, 255, 255, 0.24);
            border-radius: 24px;
            padding: 1.4rem 1.75rem;
            margin-bottom: 1.2rem;
            backdrop-filter: blur(18px);
        }

        .meeting-banner h2 {
            font-family: 'Syne', sans-serif;
            margin: 0.35rem 0 0 0;
            font-size: 1.7rem;
            font-weight: 800;
            color: #FFFFFF;
            line-height: 1.2;
        }

        /* Insight Badges */
        .insight-badge {
            display: inline-block;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            padding: 5px 13px;
            border-radius: 999px;
            margin-bottom: 0.9rem;
        }
        .badge-violet { background: rgba(139, 92, 246, 0.28); color: #E9D5FF; border: 1px solid #A855F7; }
        .badge-rose   { background: rgba(255, 46, 147, 0.26); color: #FFC2E2; border: 1px solid #FF2E93; }
        .badge-mint   { background: rgba(0, 240, 255, 0.22);  color: #B5FAFF; border: 1px solid #00F0FF; }

        /* Liquid Rainbow Primary Button */
        .stButton > button[kind="primary"] {
            background: linear-gradient(110deg, #FF2E93, #8B5CF6, #00D2FF, #FF6B00) !important;
            background-size: 260% 260% !important;
            animation: rainbowFlow 4s ease infinite !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 16px !important;
            padding: 0.75rem 1.5rem !important;
            font-family: 'Syne', sans-serif !important;
            font-weight: 700 !important;
            font-size: 0.98rem !important;
            box-shadow: 0 12px 32px rgba(255, 46, 147, 0.45) !important;
            transition: all 0.28s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        }

        .stButton > button[kind="primary"]:hover {
            transform: translateY(-3px) scale(1.02);
            box-shadow: 0 16px 40px rgba(0, 240, 255, 0.50) !important;
        }

        .stButton > button[kind="secondary"],
        .stDownloadButton > button {
            background: rgba(255, 255, 255, 0.08) !important;
            color: #FFFFFF !important;
            border: 1.5px solid rgba(255, 255, 255, 0.20) !important;
            border-radius: 16px !important;
            font-weight: 600 !important;
            backdrop-filter: blur(12px);
            transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        }

        .stButton > button[kind="secondary"]:hover,
        .stDownloadButton > button:hover {
            border-color: #00F0FF !important;
            background: rgba(0, 240, 255, 0.16) !important;
            transform: translateY(-2px);
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(255, 255, 255, 0.07);
            padding: 6px;
            border-radius: 18px;
            border: 1.5px solid rgba(255, 255, 255, 0.14);
            backdrop-filter: blur(16px);
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 13px !important;
            padding: 8px 18px !important;
            font-family: 'Syne', sans-serif !important;
            font-weight: 700 !important;
            color: var(--muted) !important;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(120deg, rgba(255, 46, 147, 0.45), rgba(0, 240, 255, 0.35)) !important;
            color: #FFFFFF !important;
            border: 1px solid rgba(255, 255, 255, 0.35) !important;
        }

        /* Inputs & Chat */
        .stTextInput input {
            border-radius: 15px !important;
            background: rgba(255, 255, 255, 0.08) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.20) !important;
            color: #FFFFFF !important;
            padding: 0.75rem 1rem !important;
        }

        [data-testid="stChatMessage"] {
            background: rgba(255, 255, 255, 0.07) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.14) !important;
            border-radius: 20px !important;
            padding: 1rem 1.25rem !important;
            backdrop-filter: blur(16px);
        }

        .transcript-box {
            max-height: 440px;
            overflow-y: auto;
            line-height: 1.8;
            font-size: 0.96rem;
            color: #EAE4FF;
            padding-right: 10px;
        }

        mark {
            background: #FF2E93;
            color: #FFFFFF;
            padding: 1px 6px;
            border-radius: 6px;
            font-weight: 600;
        }
        </style>

        <!-- Wild Cinematic Animated Canvas (No Stars) -->
        <div class="cinema-bg">
            <div class="cyber-grid"></div>
            <div class="blob blob-1"></div>
            <div class="blob blob-2"></div>
            <div class="blob blob-3"></div>
            <div class="blob blob-4"></div>
            <div class="blob blob-5"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero():
    st.markdown(
        """
        <div class="hero-wrap">
            <div class="brand-pill">
                <div class="waveform">
                    <span></span><span></span><span></span><span></span>
                </div>
                AuraNote Studio
            </div>
            <h1 class="hero-title">
                Turn any video into <span class="hero-serif">wildly clear</span> intelligence.
            </h1>
            <p class="hero-sub">
                Drop a YouTube link or recording. Get structured summaries, action items,
                key decisions, and a transcript-grounded AI chat in seconds.
            </p>
            <div class="tech-chips">
                <span class="chip">⚡ Whisper STT</span>
                <span class="chip">🌶️ Sarvam Hinglish</span>
                <span class="chip">🚀 Groq LLM</span>
                <span class="chip">🧠 Chroma RAG</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

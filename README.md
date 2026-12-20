# AuraNote — AI Video & Meeting Assistant

AuraNote is an AI-powered video and meeting assistant that transforms YouTube videos and audio/video recordings into structured, searchable, and actionable meeting notes.

It combines speech-to-text transcription, LLM-powered summarization, and Retrieval-Augmented Generation (RAG) to help users understand and interact with their recorded content.

## Features

- **Multiple Input Sources:** Process YouTube videos and uploaded audio/video files.
- **Speech Transcription:** Generate transcripts using OpenAI Whisper.
- **Multilingual Support:** Transcribe and translate Hindi/Hinglish content into English using Sarvam AI.
- **AI Summarization:** Generate concise summaries and executive overviews.
- **Action Item Extraction:** Automatically identify tasks and follow-up actions.
- **Decision Extraction:** Extract important decisions and key discussion points.
- **RAG-Based Chatbot:** Ask questions about processed meeting transcripts using ChromaDB.
- **Semantic Search:** Retrieve relevant transcript content using Hugging Face embeddings.
- **Export Options:** Download meeting notes and transcripts in supported formats.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Speech Recognition | OpenAI Whisper |
| Speech Translation | Sarvam AI |
| LLM Provider | Groq |
| LLM Framework | LangChain |
| Vector Database | ChromaDB |
| Embeddings | Hugging Face |
| Video Download | yt-dlp |
| Audio Processing | FFmpeg, Pydub |

## Application Workflow

1. **Input:** Provide a YouTube URL or upload an audio/video file.
2. **Audio Processing:** Extract and prepare audio for transcription.
3. **Transcription:** Convert speech into text using Whisper or Sarvam AI.
4. **Summarization:** Generate meeting summaries and structured insights using LangChain and Groq.
5. **Information Extraction:** Identify action items, key decisions, and important discussion points.
6. **RAG Pipeline:** Store transcript chunks in ChromaDB and retrieve relevant information for contextual question answering.
7. **Export:** Download the generated notes and transcript.

## Project Structure

```text
AI_Video_Agent/
│
├── core/
│   ├── transcriber.py
│   ├── summarizer.py
│   ├── extractor.py
│   ├── rag_engine.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── .streamlit/
├── app.py
├── main.py
├── ui_styles.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Video_Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg and ensure it is accessible through your system PATH.

### 5. Configure environment variables

Create a `.env` file in the project root and configure the required API credentials.


### 6. Run the application

```bash
streamlit run app.py
```

## Future Improvements

- Support for additional languages.
- Improved transcription performance.
- Enhanced speaker identification.
- Persistent meeting history.
- Advanced search and retrieval capabilities.
- Cloud deployment.

---

**AuraNote — Turn conversations into actionable knowledge.**
<img width="1353" height="632" alt="Screenshot 2026-12-20 182921" src="https://github.com/user-attachments/assets/8fdf4c88-9cb0-481a-b69d-c93381fd6291" />
<img width="1354" height="629" alt="Screenshot 2026-12-20 202817" src="https://github.com/user-attachments/assets/b02c5f6f-b23b-4487-b09c-941c4bebc97a" />
<img width="1349" height="628" alt="Screenshot 2026-12-20 202856" src="https://github.com/user-attachments/assets/caad7fb4-f72e-4092-bdba-4598dce81d9e" />

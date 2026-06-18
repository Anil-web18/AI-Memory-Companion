# 🧠 AI Memory Companion
### Personalized Long-Term Context Assistant

An AI assistant that learns your habits, preferences, goals, and conversations over time — and uses that memory to give you deeply personalized responses every session.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| LLM | Gemini 1.5 Flash / OpenAI GPT-4o-mini |
| Orchestration | LangChain |
| Vector Store | FAISS |
| Database | SQLite + SQLAlchemy |
| Embeddings | Google Generative AI / OpenAI |

---

## Features

- 💬 **Persistent Chat** — remembers conversations across sessions
- 🧠 **Auto Memory Extraction** — detects facts, preferences, goals, habits from your messages
- 🔍 **Semantic Memory Search** — FAISS-powered similarity retrieval
- 📉 **Memory Decay** — relevance scores degrade for unused memories
- 🗂️ **Memory Viewer** — browse, filter, and delete your memories
- 👤 **Multi-user** — each user gets their own isolated memory space

---

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/anilguruputhra/ai-memory-companion.git
cd ai-memory-companion

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# 4. Run the app
streamlit run main.py
```

---

## Project Structure

```
ai-memory-companion/
├── app/
│   ├── core/
│   │   ├── config.py          # env + settings
│   │   └── database.py        # SQLite schema
│   ├── memory/
│   │   ├── embeddings.py      # embedding model wrapper
│   │   ├── vector_store.py    # FAISS operations
│   │   └── memory_manager.py  # save/search/decay/delete
│   ├── services/
│   │   ├── llm.py             # Gemini / OpenAI LLM
│   │   └── chain.py           # RAG chain + auto-extraction
│   └── ui/
│       ├── chat.py            # Chat tab UI
│       └── memory_viewer.py   # Memory browser UI
├── data/
│   ├── faiss_index/           # Per-user FAISS indexes
│   └── memory.db              # SQLite database
├── main.py                    # Streamlit entrypoint
├── requirements.txt
└── .env.example
```

---

## Memory Types

| Type | Trigger Examples |
|------|-----------------|
| `fact` | "My name is...", "I work at...", "I live in..." |
| `preference` | "I love...", "I prefer...", "I hate..." |
| `goal` | "I want to...", "My goal is...", "I plan to..." |
| `habit` | "I usually...", "Every morning I...", "I always..." |

---

## Environment Variables

```env
GEMINI_API_KEY=your_key
OPENAI_API_KEY=your_key        # optional fallback
LLM_PROVIDER=gemini            # gemini or openai
GEMINI_MODEL=gemini-1.5-flash
MEMORY_DECAY_DAYS=30
MAX_MEMORY_RESULTS=5
```

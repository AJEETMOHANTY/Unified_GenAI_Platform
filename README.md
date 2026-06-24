# Workflow
```
                    User Input
                         │
          ┌──────────────┴──────────────┐
          │                             │
     Meeting Mode                 YouTube Mode
          │                             │
     Audio/Video                  YouTube URL
          │                             │
     Transcription               Transcript Fetch
          └──────────────┬──────────────┘
                         │
                 Shared Processing Layer
                         │
            Chunking / Embeddings / RAG
                         │
              Vector Store (FAISS)
                         │
                  Gemini / Ollama
                         │
         ┌──────────────┴──────────────┐
         │                             │
     Meeting Insights             YouTube QA
     Action Items                 Video Chat
     Summary                      Retrieval
```

# Folder Structure
```
ai-intelligence-platform/
│
├── app/
│   ├── main.py
│   ├── routes/
│   │   ├── meeting_routes.py
│   │   └── youtube_routes.py
│   │
│   ├── services/
│   │   ├── transcription/
│   │   │   ├── whisper_service.py
│   │   │   └── youtube_transcript.py
│   │   │
│   │   ├── rag/
│   │   │   ├── chunking.py
│   │   │   ├── embeddings.py
│   │   │   ├── vector_store.py
│   │   │   └── retrieval.py
│   │   │
│   │   ├── llm/
│   │   │   ├── gemini.py
│   │   │   └── ollama.py
│   │   │
│   │   ├── meeting/
│   │   │   ├── summarizer.py
│   │   │   ├── tasks.py
│   │   │   └── action_items.py
│   │   │
│   │   └── youtube/
│   │       ├── qa_chain.py
│   │       └── video_summary.py
│   │
│   ├── workflows/
│   │   ├── meeting_graph.py
│   │   └── youtube_graph.py
│   │
│   ├── models/
│   │   └── state.py
│   │
│   └── utils/
│       ├── logger.py
│       └── config.py
│
├── frontend/
│
├── requirements.txt
├── .env
├── README.md
└── docker-compose.yml
```

# AI Knowledge & Meeting Intelligence Platform

• Built a modular GenAI platform supporting Meeting Intelligence and YouTube RAG workflows using LangChain, LangGraph, Gemini API, FAISS, and Whisper.

• Designed scalable multi-pipeline architecture with reusable chunking, embedding, retrieval, and vector search components.

• Implemented meeting transcription, action-item extraction, AI summaries, and YouTube semantic question-answering using Retrieval-Augmented Generation (RAG).

• Developed workflow-based orchestration using LangGraph with state management, persistence, and modular processing pipelines.

• Integrated Whisper, Gemini, Ollama, FAISS, and HuggingFace Embeddings to support scalable long-context document and transcript processing.

# Workflow 2
```
Mix/
│
├── app/
│
│   ├── main.py
│
│   ├── api/
│   │   └── routes/
│   │       ├── meeting_routes.py
│   │       └── youtube_routes.py
│
│   ├── services/
│   │
│   │   ├── infrastructure/
│   │   │
│   │   │   ├── llm/
│   │   │   │   ├── gemini_service.py
│   │   │   │   └── ollama_service.py
│   │   │   │
│   │   │   ├── embeddings/
│   │   │   │   └── embedding_service.py
│   │   │   │
│   │   │   ├── vectorstore/
│   │   │   │   └── faiss_service.py
│   │   │   │
│   │   │   ├── transcription/
│   │   │   │   ├── whisper_service.py
│   │   │   │   └── youtube_transcript_service.py
│   │   │   │
│   │   │   └── rag/
│   │   │       ├── chunking_service.py
│   │   │       ├── retrieval_service.py
│   │   │       └── rag_pipeline.py
│   │
│   │   └── domains/
│   │       ├── meeting/
│   │       │   ├── summarizer.py
│   │       │   ├── task_extractor.py
│   │       │   └── insights.py
│   │       │
│   │       └── youtube/
│   │           ├── qa_chain.py
│   │           └── video_summary.py
│
│   ├── workflows/
│   │   ├── meeting_graph.py
│   │   ├── youtube_graph.py
│   │   └── shared_nodes.py
│
│   ├── models/
│   │   ├── state.py
│   │   └── schemas.py
│
│   ├── storage/
│   │   ├── uploads/
│   │   ├── transcripts/
│   │   ├── vectorstores/
│   │   └── outputs/
│
│   ├── database/
│   │   └── sqlite.db
│
│   └── utils/
│       ├── config.py
│       ├── logger.py
│       └── helpers.py
│
├── frontend/
│   └── streamlit_app.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env
└── README.md
```

```
                USER INPUT
                     │
      ┌──────────────┴──────────────┐
      │                             │
 Meeting Intelligence         YouTube Intelligence
      │                             │
 Audio/Video Upload          YouTube URL
      │                             │
 Whisper Transcription      Transcript Extraction
      └──────────────┬──────────────┘
                     │
              Shared AI Pipeline
                     │
      Chunking → Embeddings → FAISS
                     │
               Retrieval Engine
                     │
              Gemini / Ollama
                     │
      ┌──────────────┴──────────────┐
      │                             │
 Meeting Insights             Video QA Chat
 Action Items                 Semantic Search
 Summaries                    Retrieval-based Answers
                     │
               SQLite Persistence
                     │
              Multi-Chat History
```
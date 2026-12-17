# ⚖️ LexAI — AI-Powered Legal Document Analyzer

<p align="center">
  <strong>Understand legal documents. Detect hidden risks. Make informed decisions.</strong>
</p>

<p align="center">
  <a href="https://bhatnjregohf4czkznappst.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Open_LexAI-gold?style=for-the-badge" />
  </a>
  <a href="https://github.com/Atul-Mor/LexAI">
    <img src="https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Framework-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/LLM-Groq-orange" />
  <img src="https://img.shields.io/badge/RAG-LangChain-green" />
  <img src="https://img.shields.io/badge/Vector_DB-FAISS-blue" />
</p>

---

## 🌐 Live Application

**Try LexAI:** https://bhatnjregohf4czkznappst.streamlit.app/

LexAI is an AI-powered legal document analysis application that helps users understand complex legal documents, identify potentially risky clauses, compare contract versions, and ask questions about their documents using conversational AI.

Instead of manually going through lengthy agreements, users can upload a PDF and use AI to extract important information, understand contractual obligations, and identify clauses that may require additional attention.

## ✨ Key Features

### 1. 📄 Upload & Analyze

Upload a legal PDF and generate a structured AI-powered analysis.

The analysis covers:

- Document type identification.
- Document title and parties involved.
- Executive summary.
- Important dates and deadlines.
- Key obligations and responsibilities.
- Payment terms and financial commitments.
- Confidentiality and intellectual property clauses.
- Termination conditions.
- Important findings and recommendations.

The application also displays document statistics, including page count, word count, indexed chunks, and estimated reading time.

### 2. 🚩 AI Red Flag Detector

Identify potentially risky clauses that may expose parties to legal or financial complications.

LexAI examines categories such as:

- Unlimited Liability & Indemnification.
- Non-Compete & Non-Solicitation.
- Intellectual Property Transfer.
- Automatic Renewal.
- Unilateral Contract Modifications.
- Governing Law & Jurisdiction.
- Liquidated Damages.
- Broad Confidentiality.
- Termination at Will.
- Waiver of Rights.

**Risk Assessment:**

Each analysis generates:
- Overall risk score (0–100).
- Risk classification: HIGH, MEDIUM, or LOW.
- Individual detected risk flags.
- Relevant clause or extracted text.
- Explanation of why the clause may be risky.
- Suggested recommendations.

Users can also download the generated risk analysis report.

### 3. ⚖️ Document Comparison

Compare two versions of a legal document to understand what has changed.

Upload:
- Document A — Original Version.
- Document B — Revised Version.

LexAI identifies:

- New clauses and additions.
- Removed clauses.
- Significant modifications.
- Changes in contractual obligations.
- Potential risk implications.
- Which version may be more favorable and why.

A structured comparison report is generated and can be downloaded.

### 4. 🌍 Jurisdiction Checker

Analyze contractual clauses in the context of a selected country or region.

Supported jurisdictions:

- 🇮🇳 India
- 🇺🇸 United States
- 🇬🇧 United Kingdom
- 🇪🇺 European Union
- 🇸🇬 Singapore
- 🇦🇺 Australia

Users can select available states, provinces, or regions to provide additional context.

The analysis helps identify clauses that may require attention regarding:

- Contract enforceability.
- Non-compete restrictions.
- Employment-related provisions.
- Intellectual property rights.
- Privacy and data protection.
- Applicable legal frameworks.

### 5. 💬 Chat with Your Document

Interact with your uploaded legal document through a conversational AI interface.

Powered by Retrieval-Augmented Generation (RAG), this feature retrieves relevant document sections before generating answers.

Example questions:

- What are the main obligations of each party?
- When does this agreement expire?
- What happens if either party breaches the contract?
- Are there any payment obligations?
- What are the confidentiality requirements?
- Who owns the intellectual property?
- Is there an automatic renewal clause?
- What are the conditions for early termination?

The chat uses document context to generate relevant answers and provides access to retrieved source excerpts.

---

## 🚀 How to Use LexAI

No local installation is required. You can use the deployed application directly.

**Step 1 — Open the application**

Visit:

https://bhatnjregohf4czkznappst.streamlit.app/

**Step 2 — Get a Groq API Key**

1. Visit [Groq Console](https://console.groq.com/).
2. Sign in or create an account.
3. Navigate to API Keys.
4. Generate your API key.
5. Copy the generated key.

**Step 3 — Connect to Groq**

1. Open the LexAI application.
2. Locate the Configuration section in the left sidebar.
3. Enter your Groq API key in the password-protected API key field.
4. Select the available AI model.
5. Wait for the successful connection confirmation.

**Step 4 — Upload a Legal Document**

1. Navigate to the Upload & Analyze tab.
2. Upload your legal document in PDF format.
3. Wait for text extraction and document indexing.
4. Click Generate Full Analysis.

**Step 5 — Explore the Features**

Once your document is uploaded, explore the other tabs:

- Red Flag Detector
- Compare Documents
- Jurisdiction Check
- Chat with Document

You can also clear the uploaded document from the sidebar when finished.

> 🔑 Each user should provide their own Groq API key. Never share your API key or commit it to a public repository.

---

## 🧠 How LexAI Works — System Architecture

LexAI combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), semantic embeddings, and vector search to provide document intelligence.

### Document Processing Pipeline

1. **PDF Upload:** The user uploads a legal PDF through the Streamlit interface.
2. **Text Extraction:** PyMuPDF extracts text and page information from the PDF.
3. **Text Chunking:** LangChain's RecursiveCharacterTextSplitter divides the extracted text into manageable chunks.
4. **Embedding Generation:** HuggingFace Sentence Transformers convert text chunks into numerical vector representations.
5. **Vector Indexing:** FAISS stores the embeddings and enables similarity-based retrieval.
6. **Context Retrieval:** Relevant document chunks are retrieved based on the user's query.
7. **LLM Processing:** The retrieved context and user query are passed to the Groq-hosted language model through LangChain.
8. **Response Generation:** LexAI generates structured explanations, document insights, and answers.

### RAG Workflow

```mermaid
flowchart TD
    A[Upload Legal PDF] --> B[PyMuPDF Text Extraction]
    B --> C[Text Cleaning and Chunking]
    C --> D[HuggingFace Embeddings]
    D --> E[FAISS Vector Database]
    E --> F[User Query]
    F --> G[Semantic Similarity Search]
    G --> H[Retrieve Relevant Chunks]
    H --> I[LangChain RAG Pipeline]
    I --> J[Groq LLM]
    J --> K[AI Generated Response]
    K --> L[Streamlit Interface]
```

### Technologies Behind the Pipeline

| Component | Technology | Purpose |
|---|---|---|
| Frontend | Streamlit | Interactive web interface |
| Language Model | Groq API | AI-powered analysis and responses |
| LLM Integration | LangChain | Prompt management and LLM orchestration |
| Embeddings | HuggingFace | Semantic text representations |
| Embedding Model | all-MiniLM-L6-v2 | Text embedding generation |
| Vector Database | FAISS | Similarity search and retrieval |
| PDF Processing | PyMuPDF | PDF text extraction |
| Text Chunking | LangChain Text Splitters | Document segmentation |
| Backend | Python | Application logic |

---

## 🛠️ Technology Stack

**Programming Language**
- Python

**Frontend**
- Streamlit
- Custom CSS

**Artificial Intelligence**
- Groq API
- GPT OSS 120B (current live application model)
- LangChain

**Natural Language Processing**
- HuggingFace Sentence Transformers
- all-MiniLM-L6-v2

**Vector Search**
- FAISS CPU

**Document Processing**
- PyMuPDF
- Recursive Character Text Splitter

**Environment Management**
- python-dotenv

**Testing & Code Quality**
- Pytest
- Ruff
- Black

---

## 📁 Project Structure

```text
LexAI/
│
├── streamlit_app.py
│
├── components/
│   ├── tab_analyze.py
│   ├── tab_risk.py
│   ├── tab_compare.py
│   ├── tab_jurisdiction.py
│   └── tab_chat.py
│
├── utils/
│   ├── pdf_processor.py
│   ├── groq_client.py
│   ├── embeddings.py
│   └── rag_chain.py
│
├── tests/
│   ├── test_pdf_processor.py
│   └── test_utils.py
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
│
├── .streamlit/
│   └── config.toml
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

### Core Modules

| File | Responsibility |
|---|---|
| `streamlit_app.py` | Main application, navigation, configuration and UI |
| `tab_analyze.py` | Document upload and AI analysis |
| `tab_risk.py` | Risk detection and scoring |
| `tab_compare.py` | Comparison of two document versions |
| `tab_jurisdiction.py` | Jurisdiction-aware clause analysis |
| `tab_chat.py` | Conversational document interaction |
| `pdf_processor.py` | PDF text extraction and chunking |
| `groq_client.py` | Groq API client initialization |
| `embeddings.py` | HuggingFace embeddings and FAISS indexing |
| `rag_chain.py` | LangChain RAG pipeline and document analysis |

---

## 🔐 Security & Privacy Considerations

- Groq API keys should never be committed to GitHub.
- Users should generate and use their own API keys.
- API keys should be entered only through the application's password-protected input.
- Avoid uploading confidential or sensitive legal documents to a public demonstration environment unless you have permission and understand the applicable data-handling implications.

---

## ⚠️ Limitations

- The application currently supports PDF uploads.
- Scanned or image-only PDFs may not produce extractable text because OCR is not implemented.
- AI-generated risk scores and recommendations are indicative, not definitive legal assessments.
- Jurisdiction checks provide preliminary AI-assisted analysis and should not be treated as verified legal compliance determinations.
- Analysis quality depends on document quality, extracted text, model capabilities, and available API usage limits.

---

## ⚖️ Legal Disclaimer

LexAI is an AI-powered legal document analysis tool developed for educational and informational purposes.

It does not provide professional legal advice, create an attorney-client relationship, or guarantee the accuracy or enforceability of any legal interpretation.

AI-generated insights, risk scores, and recommendations should always be reviewed by a qualified legal professional before making legal or contractual decisions.

---

## 👨‍💻 Author

**Atul Mor**

GitHub: [@Atul-Mor](https://github.com/Atul-Mor)

Project Repository: [LexAI](https://github.com/Atul-Mor/LexAI)

Live Application: [Try LexAI](https://bhatnjregohf4czkznappst.streamlit.app/)

---

<p align="center">
  <strong>⚖️ LexAI — Making Legal Documents Easier to Understand.</strong>
  <br/>
  Built with Python, Streamlit, Groq and LangChain.
</p>

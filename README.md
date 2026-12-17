# 📚 AI Research Paper Assistant
### An AI-powered RAG application for understanding and exploring academic research papers.

**ResearchAI** is an intelligent research assistant that helps users interact with academic research papers using Natural Language Processing, semantic search, and Retrieval-Augmented Generation (RAG).

Instead of manually searching through lengthy research documents, users can upload a PDF, ask questions in natural language, and receive context-aware answers generated using Google's Gemini API.

---

## 🚀 Live Demo

**Live Application:** [ResearchAI – AI Research Paper Assistant](https://ai-research-paper-assistant-pr6sxwqkjq57wknr8gkajx.streamlit.app/)

**GitHub Repository:** [AI Research Paper Assistant](https://github.com/suganthenp-debug/AI-Research-Paper-Assistant)

---

## ✨ Key Features

- **PDF Document Upload:** Upload academic research papers in PDF format.
- **Intelligent Text Extraction:** Extracts meaningful text and page information from research documents.
- **Smart Text Chunking:** Divides extracted content into manageable, overlapping text chunks.
- **Semantic Search:** Retrieves relevant information based on the meaning of the user's question.
- **Vector Database:** Stores document embeddings using ChromaDB for efficient similarity-based retrieval.
- **AI-Powered Question Answering:** Uses Google's Gemini API to generate answers based on retrieved document context.
- **Source-Aware Responses:** Provides references to retrieved chunks so users can trace answers back to the uploaded research paper.
- **Single Active Document:** Uploading a new paper replaces the previously active document.
- **Interactive Web Interface:** A clean, user-friendly research workspace built with Streamlit.

---

## 🧠 How It Works

ResearchAI follows a Retrieval-Augmented Generation (RAG) workflow.

1. **Upload:** The user uploads an academic research paper in PDF format.
2. **Text Extraction:** PyPDF extracts text and page numbers from the document.
3. **Text Chunking:** The extracted content is divided into smaller, overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts the chunks into numerical vector representations.
5. **Vector Storage:** ChromaDB stores the embeddings and associated document information.
6. **Question Processing:** The user's question is converted into an embedding.
7. **Semantic Retrieval:** The vector database retrieves the most relevant document chunks.
8. **Context Building:** Retrieved information is organized into a structured context.
9. **Answer Generation:** Gemini generates a response using the retrieved context.
10. **Source Presentation:** The application displays the generated answer along with relevant source information.

---

## 🏗️ Project Architecture

```text
AI-Research-Paper-Assistant/
│
├── app.py
│
├── src/
│   ├── document_processing/
│   │   ├── pdf_reader.py
│   │   └── text_chunker.py
│   │
│   ├── embeddings/
│   │   └── embedding_generator.py
│   │
│   ├── retrieval/
│   │   └── vector_store.py
│   │
│   └── generation/
│       ├── gemini_client.py
│       ├── context_builder.py
│       ├── prompt_template.py
│       └── rag_pipeline.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered answer generation |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Semantic text embeddings |
| ChromaDB | Vector database and similarity search |
| PyPDF | PDF text extraction |
| NumPy | Numerical operations |
| python-dotenv | Environment variable management |

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/suganthenp-debug/AI-Research-Paper-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Research-Paper-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your actual API key or `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔐 Environment Variables

The application requires the following environment variable:

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Google Gemini API key |

For Streamlit Community Cloud deployment, configure this variable through the application's Secrets settings.

---

## 🎯 Project Objectives

- Simplify the process of understanding academic research papers.
- Reduce the time required to manually search through lengthy documents.
- Apply semantic search to retrieve meaningful information.
- Demonstrate the practical implementation of Retrieval-Augmented Generation.
- Integrate Large Language Models with document retrieval systems.

---

## 🔮 Future Enhancements

- Support for multiple research papers simultaneously.
- Research paper summarization.
- Comparison of multiple academic papers.
- Exporting AI-generated answers and summaries.
- Advanced citation and reference extraction.
- Conversation history and persistent user sessions.

---

## 👨‍💻 Author

**Suganthen P**

GitHub: [@suganthenp-debug](https://github.com/suganthenp-debug)

---

## ⭐ Support

If you find this project interesting or useful, consider giving this repository a ⭐ on GitHub!

**Built with Python, RAG, and Gemini AI.**
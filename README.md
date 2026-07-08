# 🤖 AI Analyst

An AI-powered document analysis application built using **Python**, **LangChain**, **OpenAI**, and **Streamlit**.

AI Analyst enables users to upload documents and datasets, ask questions in natural language, compare multiple documents, analyze structured data, generate executive reports, and export AI-generated reports in multiple formats using **Retrieval-Augmented Generation (RAG)**.

---

---

# 📸 Application Preview

## 🏠 Home Dashboard

![Home](assets/home.png)

---

## 📂 Upload & Process Documents

![Upload](assets/upload.png)

---

## 💬 AI Chat & Question Answering

![Chat](assets/chat.png)

---

# ✨ Features

## 📄 Multi-Document RAG

- Upload and analyze multiple documents simultaneously.
- Ask questions across all uploaded documents.
- Retrieve relevant information using semantic search with FAISS.
- Context-aware responses powered by Retrieval-Augmented Generation (RAG).

---

## 🤖 AI-Powered Question Answering

- Ask questions in natural language.
- Get intelligent answers from uploaded documents.
- Supports conversational follow-up questions using memory.

---

## 📊 Structured Data Analysis

Analyze structured datasets including:

- CSV files
- Excel (.xlsx) files

Capabilities include:

- Dataset overview
- Row and column information
- Column names
- AI-powered dataset analysis

---

## 📑 Executive Report Generation

Generate professional executive reports containing:

- Executive Summary
- Key Findings
- Insights
- Recommendations
- Conclusion

---

## 🔍 Multi-Document Comparison

Compare multiple uploaded documents to identify:

- Similarities
- Differences
- Common themes
- Missing information
- Contradictions

---

## 🧠 AI Agent with Multiple Tools

The application uses a LangChain Agent capable of selecting the appropriate tool automatically.

Implemented tools include:

- 📄 Document Retrieval Tool
- 📊 Data Analysis Tool
- 📋 DataFrame Information Tool
- 📑 Executive Report Tool
- 🔍 Multi-Document Comparison Tool

---

## 💬 Conversational Memory

- Maintains chat history during the session.
- Supports contextual follow-up questions.

---

## 📁 Supported File Types

The application currently supports:

- PDF
- CSV
- Excel (.xlsx)

---

## 📤 Report Export

Generated reports can be exported as:

- PDF (.pdf)
- Microsoft Word (.docx)
- Microsoft PowerPoint (.pptx)
- Markdown (.md)
- Plain Text (.txt)

---

## 🖥️ Streamlit Interface

- Interactive web interface
- File upload support
- Chat interface
- Report generation
- Report export

---

## 🏗️ Modular Architecture

The project follows a modular structure for better scalability and maintainability.

Modules include:

- Document Loader
- Text Splitter
- Vector Database
- Retriever
- LangChain Agent
- Analysis Engine
- Data Analysis
- Multi-Document Comparison
- Report Generation
- Report Export
- Streamlit UI

---

# ⚙️ Tech Stack

- Python
- LangChain
- OpenAI API
- Streamlit
- FAISS
- Pandas
- OpenPyXL
- ReportLab
- python-docx
- python-pptx

---

# 📂 Project Structure

```
AI-Analyst/
│
├── data/
├── data_analysis/
├── LOADER/
├── multi_file/
├── prompts/
├── report_export/
├── reporting/
├── reports/
├── tools/
├── ui/
│
├── agent.py
├── ai_analyst.py
├── analysis_engine.py
├── analyzer.py
├── app.py
├── chain.py
├── memory.py
├── retriever.py
├── router.py
├── text_splitter.py
├── vectordb.py
├── requirements.txt
└── README.md
```

---

# 🔄 Workflow

1. Upload one or more documents or datasets.
2. Documents are loaded and processed.
3. Text is split into chunks.
4. Chunks are converted into embeddings.
5. Embeddings are stored in a FAISS vector database.
6. The retriever finds the most relevant context.
7. The LangChain Agent selects the appropriate tool.
8. The LLM generates an intelligent response.
9. Users can generate executive reports.
10. Reports can be exported in multiple formats.

---

# 🚀 Installation

Clone the repository

```bash
git clone <your-repository-url>
```

Move into the project

```bash
cd AI-Analyst
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
OPENAI_API_KEY=your_openai_api_key
```

Run the application

```bash
streamlit run app.py
```

---

# 📌 Current Capabilities

- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Multi-document analysis
- ✅ AI-powered question answering
- ✅ Semantic search using FAISS
- ✅ LangChain Agent
- ✅ Tool-based architecture
- ✅ Executive report generation
- ✅ Multi-document comparison
- ✅ CSV & Excel analysis
- ✅ Conversational memory
- ✅ Streamlit interface
- ✅ Export reports to PDF, DOCX, PPTX, Markdown and Text

---

# 📈 Future Improvements

- Additional document formats
- Cloud deployment
- User authentication
- Database integration
- Source citations
- Dashboard visualizations
- REST API support

---

# 👨‍💻 Author

**Deepansh Mehta**

Computer Science Engineering Student

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!

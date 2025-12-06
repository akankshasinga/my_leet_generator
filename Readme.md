# 🧠 My Offline LeetCode-Style AI Code Generator

### A Private, Local, RAG-Powered C++ Solution Bot Using Ollama + DeepSeek + FastAPI + Streamlit

This project is a fully offline, privacy-preserving AI assistant that generates **LeetCode solutions in _my own coding style_**.  
It uses:

- My past solved LeetCode problems (C++ code)
- Local embeddings (nomic-embed-text running on Ollama)
- A local LLM (deepseek-coder running on Ollama)
- FastAPI backend for processing
- Streamlit UI for text/image input

No data leaves my system — everything runs **100% locally**.

---

## 🚀 Features

### ✅ **Offline & Private**

- Uses Ollama models locally
- No cloud APIs required
- Safe for company pipelines and private code

### ✅ **Learns _My_ C++ Coding Style**

- RAG (Retrieval Augmented Generation) pulls my past LeetCode solutions
- AI generates new solutions that mimic my variable names, formatting, STL usage, logic patterns

### ✅ **Supports Text + Image Input**

- Upload a screenshot of any coding question
- OCR (Tesseract) extracts text
- Or directly paste the question in text box

### ✅ **FastAPI Backend**

- `/solve` endpoint returns a compiled C++ solution in my style
- Streamlit UI consumes this API
- Easily integratable into CI/CD pipelines

### ✅ **Streamlit UI**

- Clean, simple interface
- Upload image or paste text
- Get generated code instantly

---

## 🧰 Tech Stack

| Component               | Technology                  |
| ----------------------- | --------------------------- |
| **Embeddings**          | `nomic-embed-text` (Ollama) |
| **LLM for code**        | `deepseek-coder` (Ollama)   |
| **Vector Database**     | ChromaDB                    |
| **Backend**             | FastAPI                     |
| **Frontend**            | Streamlit                   |
| **OCR (Image to Text)** | Tesseract + Pytesseract     |
| **Language**            | Python + C++                |

---

## 📁 Folder Structure

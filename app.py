from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
import subprocess

# ==== CONFIG ====
EMBED_MODEL = "nomic-embed-text"
VECTOR_DB_PATH = "vectorstore/leetcode_db"
OLLAMA_BASE_URL = "http://localhost:11434"
LLM_MODEL = "deepseek-coder"  # your main coding model

app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


def ask_ollama(prompt: str, model: str = LLM_MODEL) -> str:
    """
    Call Ollama locally via command line.
    """
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    if result.returncode != 0:
        return f"Error calling Ollama:\n{result.stderr.decode('utf-8')}"

    return result.stdout.decode("utf-8")


@app.post("/solve")
async def solve(req: QuestionRequest):
    question = req.question

    # 1) Load embeddings + vector DB
    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL,
        base_url=OLLAMA_BASE_URL,
    )

    db = Chroma(
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embeddings,
    )

    # 2) Retrieve your closest past solutions
    similar_docs = db.similarity_search(question, k=2)
    style_context = "\n\n".join([d.page_content for d in similar_docs])

    # 3) Construct prompt for deepseek-coder
    prompt = f"""
You are my personal LeetCode assistant. Your job is to generate C++ code
EXACTLY in my personal coding style based on my past solutions.

⚠️ IMPORTANT RULES — FOLLOW ALL STRICTLY:
1. ONLY output valid, clean, compilable C++17 code.
2. Output MUST start with:   class Solution {{
3. DO NOT critique, review, rewrite, or analyze my previous code.
4. Treat ALL code inside <MY_PAST_SOLUTIONS> as perfect.
5. DO NOT generate complicated hacks (no __int128, no builtin_ctz, no templates).
6. DO NOT create nonsense expressions.
7. Write simple, clean code following MY patterns:
   - use map<int,int>, vector<int>
   - use simple loops (for, while)
   - use variables like n, num, rem
   - clean function structure
8. DO NOT output extra text. ONLY the C++ solution.

NEW PROBLEM:
{question}

MY CODING STYLE (DO NOT CRITICIZE, ONLY LEARN FROM IT):
<MY_PAST_SOLUTIONS>
{style_context}
</MY_PAST_SOLUTIONS>

NOW WRITE THE SOLUTION BELOW.
Only output the C++ code, nothing else.
"""



    # FORCE model to output only real C++ code
    # remove any junk before the actual C++ class
    idx = solution.find("class Solution")
    if idx != -1:
        solution = solution[idx:]
    else:
        # fallback: ask again with an ultra-strict direct prompt
        retry_prompt = f"Write ONLY valid C++ code starting with 'class Solution'. Problem: {question}"
        solution = ask_ollama(retry_prompt)

    return {"solution": solution}

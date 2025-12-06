import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings


EMBED_MODEL = "nomic-embed-text"

def load_files(root):
    docs = []
    for subdir, dirs, files, in os.walk(root):
        for f in files:
            if f.endswith((".py", ".java", ".js", ".ts", ".cpp")):
                path = os.path.join(subdir, f)
                with open(path, "r", encoding="utf-8", errors="ignore") as file:
                    docs.append((path, file.read()))
    return docs

def ingest(root, db_path):
    print(f"Indexing LeetCode solutions from: {root}")

    docs = load_files(root)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150
    )

    texts = []
    metas = []

    for path, content in docs:
        chunks = splitter.split_text(content)
        for chunk in chunks:
            texts.append(chunk)
            metas.append({"source": path})

    embeddings = OllamaEmbeddings(
    model=EMBED_MODEL,
    base_url="http://localhost:11434"
)


    db = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metas,
        persist_directory=db_path
    )

    db.persist()
    print("Ingestion complete. Vector DB stored at:", db_path)


if __name__ == "__main__":
    ingest("leetcode_solutions", "vectorstore/leetcode_db")

from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import WebBaseLoader
from langchain_huggingface import HuggingFaceEmbeddings
import os

load_dotenv()

def create_vectorstore():
    urls = [
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/",
        "https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/",
    ]

    docs = [WebBaseLoader(url).load() for url in urls]
    docs_list = [item for sublist in docs for item in sublist]

    text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=100,
        chunk_overlap=0
    )
    doc_splits = text_splitter.split_documents(docs_list)

    # ✅ Free, No Quota Embeddings
    embedding_function = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-mpnet-base-v2"
    )

    vectorstore = Chroma(
        collection_name="rag-chroma",
        embedding_function=embedding_function,
        persist_directory="./.chroma",
    )

    batch_size = 10
    for i in range(0, len(doc_splits), batch_size):
        batch = doc_splits[i:i + batch_size]
        vectorstore.add_documents(batch)

    return vectorstore


# Create retriever or load existing
try:
    retriever = Chroma(
        collection_name="rag-chroma",
        persist_directory="./.chroma",
        embedding_function=HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2"
        ),
    ).as_retriever()
except:
    if __name__ == "__main__":
        create_vectorstore()
    retriever = None


if __name__ == "__main__":
    create_vectorstore()

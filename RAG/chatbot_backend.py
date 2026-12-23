
import os
import sqlite3
import tempfile
import requests

from typing import Annotated, TypedDict

from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
)
from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig

from langchain_ollama import ChatOllama, OllamaEmbeddings

from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langgraph.graph import StateGraph, START
from langgraph.graph import END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition

from langgraph.checkpoint.sqlite import SqliteSaver


# ============================================================
#                    CONFIGURATION
# ============================================================

OLLAMA_BASE_URL = "http://localhost:11434"

CHAT_MODEL = "llama3.2:latest"
EMBEDDING_MODEL = "embeddinggemma:300m"

# Add your Alpha Vantage API key here.
ALPHA_VANTAGE_API_KEY = "AYHQXGHBMTEJXZIB"

DATABASE_PATH = "chatbot_history.db"


# ============================================================
#                    OLLAMA INITIALIZATION
# ============================================================

llm = ChatOllama(
    model=CHAT_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)

embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
    base_url=OLLAMA_BASE_URL
)


# ============================================================
#                    GLOBAL VARIABLES
# ============================================================

# Stores PDF retrievers separately for each conversation.
THREAD_RETRIEVERS = {}

# Stores PDF metadata separately for each conversation.
THREAD_DOCUMENTS = {}


# ============================================================
#                       CALCULATOR TOOL
# ============================================================

@tool
def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression.

    Use this tool only when the user asks for a calculation.
    Example: 25 * 10 + 50
    """

    try:
        import numexpr

        result = numexpr.evaluate(expression).item()

        return str(result)

    except Exception as error:
        return f"Calculation error: {error}"


# ============================================================
#                   DUCKDUCKGO SEARCH TOOL
# ============================================================

search_tool = DuckDuckGoSearchRun(
    region="us-en"
)

search_tool.name = "duckduckgo_search"
search_tool.description = (
    "Search the web for current information when the user "
    "explicitly asks for a search or needs up-to-date information."
)


# ============================================================
#                     STOCK PRICE TOOL
# ============================================================

@tool
def get_stock_price(symbol: str) -> str:
    """
    Get the latest available stock price using Alpha Vantage.

    Use this tool when the user asks about a stock price.
    Example symbol: IBM, AAPL, MSFT.
    """

    try:

        url = "https://www.alphavantage.co/query"

        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol.upper(),
            "apikey": ALPHA_VANTAGE_API_KEY
        }

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        quote = data.get("Global Quote", {})

        if not quote:
            return (
                "Unable to retrieve stock information. "
                "Check the stock symbol and API key."
            )

        price = quote.get("05. price", "Unavailable")
        change = quote.get("09. change", "Unavailable")
        percentage = quote.get(
            "10. change percent",
            "Unavailable"
        )

        return (
            f"Stock: {symbol.upper()}\n"
            f"Price: ${price}\n"
            f"Change: {change}\n"
            f"Change Percentage: {percentage}"
        )

    except Exception as error:
        return f"Stock lookup error: {error}"


# ============================================================
#                       PDF INGESTION
# ============================================================

def ingest_pdf(
    pdf_bytes: bytes,
    thread_id: str,
    filename: str
) -> dict:
    """
    Process an uploaded PDF and create a thread-specific FAISS index.
    """

    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")

    try:

        # Save uploaded PDF temporarily.
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temp_file:

            temp_file.write(pdf_bytes)
            temp_path = temp_file.name

        try:

            # Load PDF pages.
            loader = PyPDFLoader(temp_path)

            documents = loader.load()

        finally:

            # Remove temporary file.
            if os.path.exists(temp_path):
                os.remove(temp_path)

        if not documents:
            raise ValueError("No readable content found in PDF.")

        # Split PDF into smaller chunks.
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = text_splitter.split_documents(documents)

        if not chunks:
            raise ValueError("Unable to create document chunks.")

        # Create FAISS vector store.
        vector_store = FAISS.from_documents(
            chunks,
            embeddings
        )

        retriever = vector_store.as_retriever(
            search_kwargs={"k": 4}
        )

        # Store retriever for this conversation.
        THREAD_RETRIEVERS.setdefault(
            str(thread_id), {}
        )[filename] = retriever

        # Store metadata.
        metadata = {
            "filename": filename,
            "chunks": len(chunks),
            "documents": len(documents)
        }

        THREAD_DOCUMENTS.setdefault(
            str(thread_id), {}
        )[filename] = metadata

        return metadata

    except Exception as error:
        raise RuntimeError(
            f"PDF ingestion failed: {error}"
        ) from error


# ============================================================
#                        RAG TOOL
# ============================================================

@tool
def rag_tool(
    query: str,
    config: RunnableConfig
) -> str:
    """
    Answer questions using PDFs uploaded in the current conversation.

    Use this tool only when the user asks about uploaded documents.
    """

    thread_id = str(
        config.get("configurable", {}).get("thread_id", "")
    )

    thread_retrievers = THREAD_RETRIEVERS.get(
        thread_id, {}
    )

    if not thread_retrievers:
        return (
            "No PDF has been indexed for this conversation. "
            "Please upload a PDF first."
        )

    try:

        # Search across PDFs uploaded to this thread.
        retrieved_documents = []

        for filename, retriever in thread_retrievers.items():

            documents = retriever.invoke(query)

            for document in documents:
                document.metadata["source_file"] = filename

            retrieved_documents.extend(documents)

        if not retrieved_documents:
            return "No relevant information found in the uploaded PDFs."

        context = "\n\n".join(
            [
                f"Source: {doc.metadata.get('source_file', 'PDF')}\n"
                f"Page: {doc.metadata.get('page', 'Unknown')}\n"
                f"Content: {doc.page_content}"
                for doc in retrieved_documents
            ]
        )

        prompt = f"""
        Answer the user's question using only the following PDF context.

        If the answer is not available in the context,
        clearly say that the PDF does not contain the information.

        PDF CONTEXT:
        {context}

        USER QUESTION:
        {query}

        Provide a clear and accurate answer.
        """

        response = llm.invoke(prompt)

        return response.content

    except Exception as error:
        return f"Document retrieval error: {error}"


# ============================================================
#                        TOOL COLLECTION
# ============================================================

tools = [
    calculator,
    search_tool,
    get_stock_price,
    rag_tool
]

llm_with_tools = llm.bind_tools(tools)


# ============================================================
#                     SYSTEM INSTRUCTIONS
# ============================================================

SYSTEM_PROMPT = """
You are a helpful, friendly AI assistant.

You can have normal conversations and use tools when necessary.

IMPORTANT CONVERSATION RULES:

1. Respond naturally to greetings such as:
   Hi, Hii, Hello, Hey, Good morning.

2. For greetings, respond conversationally.
   Example:
   User: Hii
   Assistant: Hi! How can I help you today?

3. For general questions, answer directly using your knowledge.

4. Never call a tool just because a tool is available.

5. Never generate fake tool calls.

6. Never display tool parameter JSON to the user.

7. Never list all available tools when the user sends
   a greeting or asks a general question.

TOOL USAGE RULES:

8. Use calculator only when a mathematical calculation is needed.

9. Use duckduckgo_search when the user requests web searching
   or when current external information is needed.

10. Use get_stock_price only when the user asks for stock prices.

11. Use rag_tool only when the user asks questions about
    an uploaded PDF or its contents.

12. If no tool is required, respond directly.

13. After receiving tool results, explain the result naturally.

14. Do not expose internal tool calls or technical parameters.

Keep your answers clear, helpful and relevant.
"""


# ============================================================
#                     LANGGRAPH CHATBOT
# ============================================================

def chatbot_node(
    state: MessagesState,
    config: RunnableConfig
):
    """
    Process conversation messages and decide whether
    a tool is required.
    """

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    response = llm_with_tools.invoke(
        messages,
        config=config
    )

    return {
        "messages": [response]
    }


# ============================================================
#                     GRAPH CONSTRUCTION
# ============================================================

builder = StateGraph(MessagesState)

# Add nodes.
builder.add_node(
    "chatbot",
    chatbot_node
)

builder.add_node(
    "tools",
    ToolNode(tools)
)

# Define workflow.
builder.add_edge(
    START,
    "chatbot"
)

# Decide whether to call a tool or finish.
builder.add_conditional_edges(
    "chatbot",
    tools_condition
)

# Return to chatbot after tool execution.
builder.add_edge(
    "tools",
    "chatbot"
)


# ============================================================
#                     CHECKPOINTER
# ============================================================

connection = sqlite3.connect(
    DATABASE_PATH,
    check_same_thread=False
)

checkpointer = SqliteSaver(connection)

# Compile graph with persistent conversation memory.
chatbot = builder.compile(
    checkpointer=checkpointer
)


# ============================================================
#                  THREAD MANAGEMENT
# ============================================================

def retrieve_all_threads() -> list:
    """
    Retrieve all conversation thread IDs from SQLite.
    """

    all_threads = []

    try:

        for checkpoint in checkpointer.list(None):

            thread_id = checkpoint.config.get(
                "configurable", {}
            ).get("thread_id")

            if thread_id and thread_id not in all_threads:
                all_threads.append(thread_id)

    except Exception as error:
        print(f"Thread retrieval error: {error}")

    return all_threads


def thread_document_metadata(thread_id: str):
    """
    Return metadata for PDFs indexed in a conversation.
    """

    documents = THREAD_DOCUMENTS.get(
        str(thread_id), {}
    )

    if not documents:
        return None

    return list(documents.values())[-1]

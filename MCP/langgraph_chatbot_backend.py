
# chatbot.py

import os
import sys
import asyncio
import threading
import logging
from pathlib import Path
from typing import TypedDict, Annotated

import aiosqlite
import requests

from dotenv import load_dotenv

from langchain_core.messages import BaseMessage
from langchain_core.tools import tool, BaseTool
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from langchain_mcp_adapters.client import MultiServerMCPClient


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Alpha Vantage API Key
ALPHA_VANTAGE_API_KEY = "AYHQXGHBMTEJXZIB"

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")


# ==========================================================
# 2. ASYNC EVENT LOOP
# ==========================================================

_ASYNC_LOOP = asyncio.new_event_loop()


def _run_event_loop():
    asyncio.set_event_loop(_ASYNC_LOOP)
    _ASYNC_LOOP.run_forever()


_ASYNC_THREAD = threading.Thread(
    target=_run_event_loop,
    daemon=True
)

_ASYNC_THREAD.start()


def _submit_async(coro):
    return asyncio.run_coroutine_threadsafe(
        coro, _ASYNC_LOOP
    )


def run_async(coro):
    return _submit_async(coro).result()


def submit_async_task(coro):
    return _submit_async(coro)


# ==========================================================
# 3. LLM - GROQ
# ==========================================================

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY
)


# ==========================================================
# 4. TOOLS
# ==========================================================

# Web Search Tool
search_tool = DuckDuckGoSearchRun(
    region="us-en"
)


# Stock Price Tool - Alpha Vantage
@tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch the latest stock quote using Alpha Vantage.

    Examples:
        AAPL - Apple
        TSLA - Tesla
        MSFT - Microsoft
        GOOGL - Google
        AMZN - Amazon
    """

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol.strip().upper(),
        "apikey": ALPHA_VANTAGE_API_KEY
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        if "Error Message" in data:
            raise ValueError(data["Error Message"])

        if "Note" in data or "Information" in data:
            raise RuntimeError(
                data.get("Note") or data.get("Information")
            )

        return data

    except requests.RequestException as error:
        raise RuntimeError(
            f"Stock API request failed: {error}"
        ) from error


# ==========================================================
# 5. MCP CLIENT
# ==========================================================

client = MultiServerMCPClient(
    {
        "arith": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [
                str(Path(__file__).with_name("arith_server.py"))
            ]
        },

        "expense": {
            "transport": "streamable_http",
            "url": "https://splendid-gold-dingo.fastmcp.app/mcp"
        }
    }
)


def load_mcp_tools() -> list[BaseTool]:
    """Load tools from configured MCP servers."""

    try:
        tools = run_async(client.get_tools())

        logger.info(
            "Loaded %d MCP tools successfully.",
            len(tools)
        )

        return tools

    except Exception:
        logger.exception("Failed to load MCP tools.")
        return []


mcp_tools = load_mcp_tools()


# Combine all tools
tools: list[BaseTool] = [
    search_tool,
    get_stock_price,
    *mcp_tools
]


# Bind tools to Groq
llm_with_tools = llm.bind_tools(tools)


# ==========================================================
# 6. STATE
# ==========================================================

class ChatState(TypedDict):
    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]


# ==========================================================
# 7. NODES
# ==========================================================

async def chat_node(state: ChatState):
    """
    LLM node.

    Generates a response or requests tool execution.
    """

    messages = state["messages"]

    response = await llm_with_tools.ainvoke(messages)

    return {
        "messages": [response]
    }


# Tool execution node
tool_node = ToolNode(tools)


# ==========================================================
# 8. SQLITE CHECKPOINTER
# ==========================================================

async def _init_checkpointer():

    conn = await aiosqlite.connect("chatbot.db")

    checkpointer = AsyncSqliteSaver(conn)

    await checkpointer.setup()

    return checkpointer


checkpointer = run_async(
    _init_checkpointer()
)


# ==========================================================
# 9. LANGGRAPH WORKFLOW
# ==========================================================

def build_graph():

    workflow = StateGraph(ChatState)

    # Add nodes
    workflow.add_node("chat_node", chat_node)
    workflow.add_node("tools", tool_node)

    # Starting edge
    workflow.add_edge(START, "chat_node")

    # Conditional routing
    workflow.add_conditional_edges(
        "chat_node",
        tools_condition
    )

    # Return to LLM after tool execution
    workflow.add_edge("tools", "chat_node")

    return workflow.compile(
        checkpointer=checkpointer
    )


chatbot = build_graph()


# ==========================================================
# 10. THREAD MANAGEMENT
# ==========================================================

async def _alist_threads():

    all_threads = set()

    async for checkpoint in checkpointer.alist(None):

        thread_id = (
            checkpoint.config
            .get("configurable", {})
            .get("thread_id")
        )

        if thread_id:
            all_threads.add(thread_id)

    return sorted(all_threads)


def retrieve_all_threads():
    return run_async(
        _alist_threads()
    )


# ==========================================================
# 11. INITIALIZATION
# ==========================================================

logger.info("Groq LangGraph chatbot initialized successfully.")

logger.info("Active model: llama-3.3-70b-versatile")

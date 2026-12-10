# # backend.py

# from langgraph.graph import StateGraph, START, END
# from typing import TypedDict, Annotated
# from langchain_core.messages import BaseMessage, HumanMessage
# from langchain_openai import ChatOpenAI
# from langgraph.checkpoint.sqlite import SqliteSaver
# from langgraph.graph.message import add_messages
# from langgraph.prebuilt import ToolNode, tools_condition
# from langchain_community.tools import DuckDuckGoSearchRun
# from langchain_core.tools import tool
# from dotenv import load_dotenv
# import sqlite3
# import requests

# load_dotenv()

# # -------------------
# # 1. LLM
# # -------------------
# llm = ChatOpenAI()

# # -------------------
# # 2. Tools
# # -------------------
# # Tools
# search_tool = DuckDuckGoSearchRun(region="us-en")

# @tool
# def calculator(first_num: float, second_num: float, operation: str) -> dict:
#     """
#     Perform a basic arithmetic operation on two numbers.
#     Supported operations: add, sub, mul, div
#     """
#     try:
#         if operation == "add":
#             result = first_num + second_num
#         elif operation == "sub":
#             result = first_num - second_num
#         elif operation == "mul":
#             result = first_num * second_num
#         elif operation == "div":
#             if second_num == 0:
#                 return {"error": "Division by zero is not allowed"}
#             result = first_num / second_num
#         else:
#             return {"error": f"Unsupported operation '{operation}'"}
        
#         return {"first_num": first_num, "second_num": second_num, "operation": operation, "result": result}
#     except Exception as e:
#         return {"error": str(e)}




# @tool
# def get_stock_price(symbol: str) -> dict:
#     """
#     Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') 
#     using Alpha Vantage with API key in the URL.
#     """
#     url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey=AYHQXGHBMTEJXZIB"
#     r = requests.get(url)
#     return r.json()



# tools = [search_tool, get_stock_price, calculator]
# llm_with_tools = llm.bind_tools(tools)

# # -------------------
# # 3. State
# # -------------------
# class ChatState(TypedDict):
#     messages: Annotated[list[BaseMessage], add_messages]

# # -------------------
# # 4. Nodes
# # -------------------
# def chat_node(state: ChatState):
#     """LLM node that may answer or request a tool call."""
#     messages = state["messages"]
#     response = llm_with_tools.invoke(messages)
#     return {"messages": [response]}

# tool_node = ToolNode(tools)

# # -------------------
# # 5. Checkpointer
# # -------------------
# conn = sqlite3.connect(database="chatbot.db", check_same_thread=False)
# checkpointer = SqliteSaver(conn=conn)

# # -------------------
# # 6. Graph
# # -------------------
# graph = StateGraph(ChatState)
# graph.add_node("chat_node", chat_node)
# graph.add_node("tools", tool_node)

# graph.add_edge(START, "chat_node")

# graph.add_conditional_edges("chat_node",tools_condition)
# graph.add_edge('tools', 'chat_node')

# chatbot = graph.compile(checkpointer=checkpointer)

# # -------------------
# # 7. Helper
# # -------------------
# def retrieve_all_threads():
#     all_threads = set()
#     for checkpoint in checkpointer.list(None):
#         all_threads.add(checkpoint.config["configurable"]["thread_id"])
#     return list(all_threads)




# ============================================================
#                    LANGGRAPH CHATBOT
# ============================================================

# ------------------------- Imports --------------------------

import sqlite3
import requests

from typing import TypedDict, Annotated

from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.prebuilt import ToolNode, tools_condition

from langchain_core.messages import BaseMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun


# ---------------------- Configuration -----------------------

load_dotenv()

DATABASE_NAME = "chatbot.db"
STOCK_API_KEY = "AYHQXGHBMTEJXZIB"


# ============================================================
#                       1. LLM SETUP
# ============================================================

llm = ChatGroq(model="openai/gpt-oss-120b")

# ============================================================
#                       2. TOOL DEFINITIONS
# ============================================================

# --------------------- Search Tool --------------------------

search_tool = DuckDuckGoSearchRun(region="us-en")


# --------------------- Calculator Tool ----------------------

@tool
def calculator(
    first_num: float,
    second_num: float,
    operation: str
) -> dict:
    """
    Perform basic arithmetic operations on two numbers.

    Supported operations:
        - add : Addition
        - sub : Subtraction
        - mul : Multiplication
        - div : Division
    """

    try:
        operations = {
            "add": lambda: first_num + second_num,
            "sub": lambda: first_num - second_num,
            "mul": lambda: first_num * second_num,
            "div": lambda: first_num / second_num
        }

        if operation not in operations:
            return {"error": f"Unsupported operation: {operation}"}

        if operation == "div" and second_num == 0:
            return {"error": "Division by zero is not allowed."}

        result = operations[operation]()

        return {
            "first_num": first_num,
            "second_num": second_num,
            "operation": operation,
            "result": result
        }

    except Exception as error:
        return {"error": str(error)}


# -------------------- Stock Price Tool ----------------------

@tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch the latest stock quote using Alpha Vantage.

    Example symbols: AAPL, TSLA, MSFT.
    """

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": STOCK_API_KEY
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}


# ---------------------- Bind Tools --------------------------

tools = [
    search_tool,
    get_stock_price,
    calculator
]

llm_with_tools = llm.bind_tools(tools)


# ============================================================
#                       3. STATE DEFINITION
# ============================================================

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# ============================================================
#                       4. NODE DEFINITIONS
# ============================================================

# ----------------------- Chat Node --------------------------

def chat_node(state: ChatState) -> dict:
    """
    Invoke the LLM with the conversation history.
    The LLM can either respond directly or request a tool.
    """

    messages = state["messages"]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }


# ----------------------- Tool Node --------------------------

tool_node = ToolNode(tools)


# ============================================================
#                       5. CHECKPOINTER
# ============================================================

# Establish SQLite database connection
conn = sqlite3.connect(
    database=DATABASE_NAME,
    check_same_thread=False
)

# Create SQLite checkpointer
checkpointer = SqliteSaver(conn=conn)


# ============================================================
#                       6. GRAPH CONSTRUCTION
# ============================================================

# Initialize StateGraph
graph = StateGraph(ChatState)

# Add nodes
graph.add_node("chat_node", chat_node)
graph.add_node("tools", tool_node)

# Define graph edges
graph.add_edge(START, "chat_node")

# Conditional routing:
# - If the LLM requests a tool -> tools node
# - Otherwise -> END
graph.add_conditional_edges(
    "chat_node",
    tools_condition
)

# Return to LLM after tool execution
graph.add_edge("tools", "chat_node")


# Compile the chatbot
workflow = graph.compile(
    checkpointer=checkpointer
)


# ============================================================
#                       7. HELPER FUNCTIONS
# ============================================================

def retrieve_all_threads() -> list:
    """
    Retrieve all unique conversation thread IDs
    stored in the SQLite checkpoint database.
    """

    all_threads = set()

    for checkpoint in checkpointer.list(None):
        thread_id = checkpoint.config["configurable"]["thread_id"]
        all_threads.add(thread_id)

    return list(all_threads)


# ============================================================
#                         END OF FILE
# ============================================================

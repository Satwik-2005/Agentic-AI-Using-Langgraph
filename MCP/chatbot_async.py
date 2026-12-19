## =======================================================
##            0. Importing langgraph modules
## =======================================================

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

## =======================================================
##           0. Importing modules from python
## =======================================================

from typing import TypedDict, Annotated
from dotenv import load_dotenv

import aiosqlite
import requests
import asyncio
import threading

## =======================================================
##          0. Importing modules from langchain
## =======================================================

from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool, BaseTool
from langchain_mcp_adapters.client import MultiServerMCPClient

## =======================================================
##   1 Loading the environment variable from .env file
## =======================================================

load_dotenv()


## =======================================================
##                  1. Calling the llm 
## =======================================================

llm = ChatGroq(model="openai/gpt-oss-120b")


## =======================================================
##                  2. Tool Calling 
## =======================================================

## ------------------------- Calculator Tool -----------------------------
@tool
def calculator(first_num: float, second_num: float, operation: str) -> dict:
    """
    Perform a basic arithmetic operation on two numbers.
    Supported operations: add, sub, mul, div
    """
    try:
        if operation == "add":
            result = first_num + second_num
        elif operation == "sub":
            result = first_num - second_num
        elif operation == "mul":
            result = first_num * second_num
        elif operation == "div":
            if second_num == 0:
                return {"error": "Division by zero is not allowed"}
            result = first_num / second_num
        else:
            return {"error": f"Unsupported operation '{operation}'"}
        
        return {"first_num": first_num, "second_num": second_num, "operation": operation, "result": result}
    except Exception as e:
        return {"error": str(e)}

## ------------------------------- BInding the tools ---------------------------
tools = [calculator]
llm_with_tools = llm.bind_tools(tools)



# ============================================================
#                       3. STATE DEFINITION
# ============================================================

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]



# ============================================================
##                3. Defining Function
# ============================================================

## -------------------------- Defining Graph ------------------
def build_graph():

    # ----------------------- Chat Node --------------------------

    async def chat_node(state: ChatState) -> dict:
        """
        Invoke the LLM with the conversation history.
        The LLM can either respond directly or request a tool.
        """

        messages = state["messages"]

        response = await llm_with_tools.ainvoke(messages)

        return {
            "messages": [response]
        }

    # ----------------------- Tool Node --------------------------
    tool_node = ToolNode(tools)
    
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

    workflow = graph.compile()

    return workflow


# ============================================================
##                 5. Creating async function 
# ============================================================

async def main():
    chatbot = build_graph()

    # Return the graph
    result = await chatbot.ainvoke({"messages": [HumanMessage(content="Find the modulus of the 1322345 and 23. Give me the answer  like a cricket commentator.")]})

    print(result["messages"][-1].content)

# ============================================================
##                    6. Defining Start Point
# ============================================================

if __name__ == "__main__":
    asyncio.run(main())
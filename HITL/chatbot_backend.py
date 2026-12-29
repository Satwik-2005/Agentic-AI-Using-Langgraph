
# backend.py

from typing import TypedDict, Annotated

import requests

from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage,
    SystemMessage
)

from langchain_core.tools import tool

from langchain_ollama import ChatOllama

from langgraph.graph import (
    StateGraph,
    START
)

from langgraph.graph.message import add_messages

from langgraph.prebuilt import (
    ToolNode,
    tools_condition
)

from langgraph.checkpoint.memory import MemorySaver

from langgraph.types import (
    interrupt,
    Command
)


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

OLLAMA_MODEL = "llama3.2:latest"

ALPHA_VANTAGE_API_KEY = "YOUR_ALPHA_VANTAGE_API_KEY"


# ==========================================================
# 2. LLM - OLLAMA
# ==========================================================

llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0
)


# ==========================================================
# 3. TOOLS
# ==========================================================

@tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch the latest stock price for a given stock symbol.

    Examples:
        AAPL - Apple
        TSLA - Tesla
        MSFT - Microsoft
    """

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol.strip().upper(),
        "apikey": "AYHQXGHBMTEJXZIB"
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


@tool
def purchase_stock(symbol: str, quantity: int) -> dict:
    """
    Simulate purchasing a given quantity of shares.

    HUMAN-IN-THE-LOOP:
    Requests human approval before confirming the purchase.
    """

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    symbol = symbol.strip().upper()

    # Pause execution and request human approval
    decision = interrupt(
        f"Approve buying {quantity} shares of {symbol}? (yes/no)"
    )

    # Continue after receiving human input
    if isinstance(decision, str) and decision.strip().lower() == "yes":

        return {
            "status": "success",
            "message": (
                f"Purchase order placed for "
                f"{quantity} shares of {symbol}."
            ),
            "symbol": symbol,
            "quantity": quantity
        }

    return {
        "status": "cancelled",
        "message": (
            f"Purchase of {quantity} shares "
            f"of {symbol} was declined by human."
        ),
        "symbol": symbol,
        "quantity": quantity
    }


# ==========================================================
# 4. BIND TOOLS WITH OLLAMA
# ==========================================================

tools = [
    get_stock_price,
    purchase_stock
]

llm_with_tools = llm.bind_tools(tools)


# ==========================================================
# 5. STATE
# ==========================================================

class ChatState(TypedDict):
    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]


# ==========================================================
# 6. NODES
# ==========================================================

# ==========================================================
# 6. NODES
# ==========================================================

SYSTEM_PROMPT = """
You are a helpful conversational AI assistant.

You can answer general questions and use financial tools
when the user explicitly requests financial information
or stock-related operations.

IMPORTANT TOOL USAGE RULES:

1. For greetings such as Hi, Hello, Hey, Good morning,
   respond normally. Never call any tool.

2. For general questions, explanations, coding doubts,
   and casual conversations, respond directly without tools.

3. Use get_stock_price only when the user explicitly
   asks for a stock price or stock market information.

4. Use purchase_stock only when the user explicitly
   requests to purchase or buy shares.

5. Never assume that the user wants to buy Apple shares,
   or any other stock.

6. Never invent a stock symbol or purchase quantity.
   Ask the user for missing information.

7. Never execute a purchase without human approval.

8. If a tool is not necessary, answer normally.
"""


def chat_node(state: ChatState):
    """Generate a response or request an appropriate tool."""

    last_message = state["messages"][-1]
    if isinstance(last_message, HumanMessage):
        greeting = last_message.content.strip().lower().rstrip("!.")
        if greeting in {
            "hi",
            "hii",
            "hello",
            "hey",
            "good morning",
            "good afternoon",
            "good evening"
        }:
            return {
                "messages": [
                    AIMessage(content="Hello! How can I help you?")
                ]
            }

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }


# Tool execution node
tool_node = ToolNode(tools)


# ==========================================================
# 7. CHECKPOINTER
# ==========================================================

memory = MemorySaver()


# ==========================================================
# 8. LANGGRAPH WORKFLOW
# ==========================================================

workflow = StateGraph(ChatState)

# Add nodes
workflow.add_node("chat_node", chat_node)
workflow.add_node("tools", tool_node)

# Starting point
workflow.add_edge(START, "chat_node")

# Conditional routing
workflow.add_conditional_edges(
    "chat_node",
    tools_condition
)

# Return to LLM after tool execution
workflow.add_edge("tools", "chat_node")

# Compile graph
chatbot = workflow.compile(
    checkpointer=memory
)


# ==========================================================
# 9. CLI APPLICATION WITH HUMAN-IN-THE-LOOP
# ==========================================================

def main():

    print("=" * 55)
    print("       OLLAMA + LANGGRAPH + HITL CHATBOT")
    print("=" * 55)

    print(f"Model: {OLLAMA_MODEL}")
    print("Type 'exit' or 'quit' to stop.\n")

    # Fixed thread ID for conversation persistence
    thread_id = "demo-thread"

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        try:

            # ------------------------------------------------
            # Run the graph
            # ------------------------------------------------

            result = chatbot.invoke(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },
                config=config
            )

            # ------------------------------------------------
            # Check for HITL interruption
            # ------------------------------------------------

            while result.get("__interrupt__"):

                interrupt_data = result["__interrupt__"][0]

                print("\n🔔 HUMAN APPROVAL REQUIRED")
                print(interrupt_data.value)

                decision = input(
                    "Your decision (yes/no): "
                ).strip().lower()

                # Resume the interrupted graph
                result = chatbot.invoke(
                    Command(resume=decision),
                    config=config
                )

            # ------------------------------------------------
            # Display final assistant response
            # ------------------------------------------------

            messages = result["messages"]

            for message in reversed(messages):

                if getattr(message, "type", None) == "ai":
                    if message.content:
                        print(f"\nBot: {message.content}\n")
                        break

        except Exception as error:

            print(f"\nError: {error}\n")


# ==========================================================
# 10. APPLICATION ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()

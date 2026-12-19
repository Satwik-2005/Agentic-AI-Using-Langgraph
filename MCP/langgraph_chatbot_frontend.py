
import queue
import uuid
import logging

import streamlit as st

from langgraph_chatbot_backend import (
    chatbot,
    retrieve_all_threads,
    submit_async_task
)

from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    HumanMessage,
    ToolMessage
)


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="LangGraph MCP Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ==========================================================
# 2. UTILITY FUNCTIONS
# ==========================================================

def generate_thread_id():
    """Generate a unique conversation ID."""
    return str(uuid.uuid4())


def add_thread(thread_id):
    """Add a thread if it does not already exist."""

    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


def reset_chat():
    """Create a new conversation."""

    thread_id = generate_thread_id()

    st.session_state["thread_id"] = thread_id
    st.session_state["message_history"] = []

    add_thread(thread_id)


def load_conversation(thread_id):
    """Load conversation history from the SQLite checkpointer."""

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        state = submit_async_task(
            chatbot.aget_state(config)
        ).result()

        return state.values.get("messages", [])

    except Exception:
        logger.exception(
            "Unable to load conversation: %s",
            thread_id
        )

        return []


def format_message_content(content):
    """Convert message content into displayable text."""

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

        for item in content:
            if isinstance(item, str):
                parts.append(item)

            elif isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(item.get("text", ""))

        return "\n".join(parts)

    return str(content)


def restore_message_history(messages):
    """Restore only user and assistant messages."""

    history = []

    for message in messages:

        if isinstance(message, HumanMessage):
            role = "user"

        elif isinstance(message, AIMessage):
            role = "assistant"

        else:
            # Ignore internal tool messages
            continue

        content = format_message_content(message.content)

        # Ignore empty AI messages containing only tool calls
        if content.strip():
            history.append({
                "role": role,
                "content": content
            })

    return history


# ==========================================================
# 3. SESSION INITIALIZATION
# ==========================================================

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

if "chat_threads" not in st.session_state:
    try:
        st.session_state["chat_threads"] = retrieve_all_threads()

    except Exception:
        logger.exception("Unable to retrieve chat threads.")
        st.session_state["chat_threads"] = []

add_thread(st.session_state["thread_id"])


# ==========================================================
# 4. SIDEBAR
# ==========================================================

st.sidebar.title("🤖 LangGraph MCP Chatbot")

if st.sidebar.button(
    "➕ New Chat",
    use_container_width=True
):
    reset_chat()
    st.rerun()


st.sidebar.header("💬 My Conversations")

for thread_id in reversed(st.session_state["chat_threads"]):

    if st.sidebar.button(
        f"Chat {thread_id[:8]}",
        key=f"thread_{thread_id}",
        use_container_width=True
    ):

        st.session_state["thread_id"] = thread_id

        messages = load_conversation(thread_id)

        st.session_state["message_history"] = (
            restore_message_history(messages)
        )

        st.rerun()


# ==========================================================
# 5. MAIN CHAT UI
# ==========================================================

st.title("🤖 AI Agent Chatbot")

st.caption(
    "Powered by Groq, LangGraph, MCP and external tools"
)


# Display existing conversation
for message in st.session_state["message_history"]:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================================
# 6. USER INPUT
# ==========================================================

user_input = st.chat_input("Ask me anything...")


if user_input:

    # ------------------------------------------------------
    # Display user message
    # ------------------------------------------------------

    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)


    # ------------------------------------------------------
    # LangGraph Configuration
    # ------------------------------------------------------

    thread_id = st.session_state["thread_id"]

    CONFIG = {
        "configurable": {
            "thread_id": thread_id
        },
        "metadata": {
            "thread_id": thread_id
        },
        "run_name": "chat_turn"
    }


    # ------------------------------------------------------
    # Assistant Response Streaming
    # ------------------------------------------------------

    with st.chat_message("assistant"):

        status_holder = {
            "box": None
        }

        def ai_only_stream():

            event_queue = queue.Queue()

            async def run_stream():

                try:

                    async for message_chunk, metadata in chatbot.astream(
                        {
                            "messages": [
                                HumanMessage(content=user_input)
                            ]
                        },
                        config=CONFIG,
                        stream_mode="messages"
                    ):

                        event_queue.put((
                            "message",
                            message_chunk,
                            metadata
                        ))

                except Exception as error:

                    logger.exception(
                        "Error while streaming chatbot response."
                    )

                    event_queue.put((
                        "error",
                        error,
                        None
                    ))

                finally:
                    event_queue.put(("done", None, None))


            # Run the async workflow on the backend event loop
            submit_async_task(run_stream())


            # Consume streamed messages
            while True:

                event_type, message_chunk, metadata = (
                    event_queue.get()
                )

                if event_type == "done":
                    break

                if event_type == "error":
                    raise RuntimeError(
                        f"Chatbot error: {message_chunk}"
                    )


                # ------------------------------------------
                # Tool Execution Status
                # ------------------------------------------

                if isinstance(message_chunk, ToolMessage):

                    tool_name = (
                        getattr(message_chunk, "name", None)
                        or "tool"
                    )

                    if status_holder["box"] is None:

                        status_holder["box"] = st.status(
                            f"🔧 Using {tool_name}...",
                            expanded=True
                        )

                    else:

                        status_holder["box"].update(
                            label=f"🔧 Using {tool_name}...",
                            state="running",
                            expanded=True
                        )

                    continue


                # ------------------------------------------
                # Stream Only Assistant Tokens
                # ------------------------------------------

                if isinstance(message_chunk, AIMessageChunk):

                    content = message_chunk.content

                    if isinstance(content, str) and content:
                        yield content


        try:

            ai_message = st.write_stream(
                ai_only_stream()
            )

            if not isinstance(ai_message, str):
                ai_message = str(ai_message)

            # Finalize tool status
            if status_holder["box"] is not None:

                status_holder["box"].update(
                    label="✅ Tool execution completed",
                    state="complete",
                    expanded=False
                )


            # --------------------------------------------------
            # Save Assistant Message
            # --------------------------------------------------

            st.session_state["message_history"].append({
                "role": "assistant",
                "content": ai_message
            })


        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )

            logger.exception(
                "Assistant response failed."
            )

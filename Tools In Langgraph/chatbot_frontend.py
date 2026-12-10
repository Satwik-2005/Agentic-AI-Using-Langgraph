
# import streamlit as st
# import uuid

# from chatbot_backend import workflow, retrieve_all_threads
# from langchain_core.messages import HumanMessage


# # ============================================================
# # 1. PAGE CONFIGURATION
# # ============================================================

# st.set_page_config(
#     page_title="LangGraph Chatbot",
#     page_icon="🤖",
#     layout="centered"
# )

# st.title("🤖 Satwik Chatbot")
# st.caption("💬 An AI chatbot powered by LangGraph and Streamlit.")


# # ============================================================
# # 2. UTILITY FUNCTIONS
# # ============================================================

# def generate_thread_id():
#     """Generate a unique ID for every conversation."""
#     return str(uuid.uuid4())


# def add_thread(thread_id):
#     """Add a new thread to the conversation list."""
#     if thread_id not in st.session_state["chat_threads"]:
#         st.session_state["chat_threads"].append(thread_id)


# def reset_chat():
#     """Start a new conversation with an empty chat history."""
#     thread_id = generate_thread_id()

#     st.session_state["thread_id"] = thread_id
#     st.session_state["message_history"] = []

#     add_thread(thread_id)


# def load_conversation(thread_id):
#     """Load previous messages from LangGraph persistence."""

#     config = {
#         "configurable": {
#             "thread_id": thread_id
#         }
#     }

#     state = workflow.get_state(config)

#     if not state.values:
#         return []

#     return state.values.get("messages", [])


# def extract_text(content):
#     """Extract readable text from message content."""

#     if isinstance(content, str):
#         return content

#     if isinstance(content, list):
#         return "\n".join(
#             block["text"]
#             for block in content
#             if isinstance(block, dict)
#             and block.get("type") == "text"
#         )

#     return str(content)


# # ============================================================
# # 3. INITIALIZE SESSION STATE
# # ============================================================

# if "message_history" not in st.session_state:
#     st.session_state["message_history"] = []

# if "chat_threads" not in st.session_state:
#     st.session_state["chat_threads"] = retrieve_all_threads()

# if "thread_id" not in st.session_state:
#     st.session_state["thread_id"] = generate_thread_id()

# # Register the current conversation.
# add_thread(st.session_state["thread_id"])


# # ============================================================
# # 4. SIDEBAR - CHAT MANAGEMENT
# # ============================================================

# st.sidebar.title("💬 Satwik's Chatbot")

# # Create a new conversation.
# if st.sidebar.button("➕ New Chat", use_container_width=True):
#     reset_chat()

# st.sidebar.divider()
# st.sidebar.header("📚 My Conversations")

# # Display all previously created conversations.
# for thread_id in st.session_state["chat_threads"]:

#     if st.sidebar.button(
#         f"🗨️ {thread_id[:8]}",
#         key=f"thread_{thread_id}",
#         use_container_width=True
#     ):

#         st.session_state["thread_id"] = thread_id

#         # Load messages belonging to the selected thread.
#         messages = load_conversation(thread_id)

#         # Convert LangChain messages into Streamlit chat history.
#         temp_messages = []

#         for message in messages:

#             if isinstance(message, HumanMessage):
#                 role = "user"
#             else:
#                 role = "assistant"

#             temp_messages.append({
#                 "role": role,
#                 "content": extract_text(message.content)
#             })

#         st.session_state["message_history"] = temp_messages


# # ============================================================
# # 5. DISPLAY CONVERSATION HISTORY
# # ============================================================

# for message in st.session_state["message_history"]:

#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])


# # ============================================================
# # 6. STREAMING RESPONSE GENERATOR
# # ============================================================

# def generate_response(user_input):

#     config = {
#         "configurable": {
#             "thread_id": st.session_state["thread_id"]
#         }
#     }

#     # Stream messages from the LangGraph workflow.
#     for message_chunk, metadata in workflow.stream(
#         {"messages": [HumanMessage(content=user_input)]},
#         config=config,
#         stream_mode="messages"
#     ):

#         content = extract_text(message_chunk.content)

#         if content:
#             yield content


# # ============================================================
# # 7. USER INPUT AND AI RESPONSE
# # ============================================================

# user_input = st.chat_input("✍️ Type your message here...")

# if user_input:

#     # Display and save the user's message.
#     st.session_state["message_history"].append({
#         "role": "user",
#         "content": user_input
#     })

#     with st.chat_message("user"):
#         st.markdown(user_input)

#     # Generate and display the AI response progressively.
#     with st.chat_message("assistant"):

#         ai_message = st.write_stream(
#             generate_response(user_input)
#         )

#     # Save the complete AI response.
#     st.session_state["message_history"].append({
#         "role": "assistant",
#         "content": ai_message
#     })




import streamlit as st
import uuid

from chatbot_backend import workflow, retrieve_all_threads
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


# ============================================================
#                    1. UTILITY FUNCTIONS
# ============================================================

def generate_thread_id():
    """Generate a unique conversation thread ID."""
    return str(uuid.uuid4())


def add_thread(thread_id):
    """Add a thread ID if it does not already exist."""
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


def reset_chat():
    """Start a new conversation."""
    thread_id = generate_thread_id()

    st.session_state["thread_id"] = thread_id
    st.session_state["message_history"] = []

    add_thread(thread_id)


def load_conversation(thread_id):
    """Load messages belonging to a selected conversation."""

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    state = workflow.get_state(config=config)

    return state.values.get("messages", [])


def extract_text(content):
    """Extract readable text from message content."""

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    text_parts.append(block.get("text", ""))

            elif isinstance(block, str):
                text_parts.append(block)

        return "\n".join(text_parts)

    return str(content)


# ============================================================
#                  2. SESSION INITIALIZATION
# ============================================================

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = retrieve_all_threads()

add_thread(st.session_state["thread_id"])


# ============================================================
#                       3. SIDEBAR
# ============================================================

st.sidebar.title("Satwik's Chatbot")

if st.sidebar.button("➕ New Chat", use_container_width=True):
    reset_chat()
    st.rerun()


st.sidebar.header("💬 My Conversations")

for thread_id in st.session_state["chat_threads"][::-1]:

    if st.sidebar.button(
        str(thread_id),
        key=f"thread_{thread_id}",
        use_container_width=True
    ):

        st.session_state["thread_id"] = thread_id

        messages = load_conversation(thread_id)

        temp_messages = []

        for msg in messages:

            if isinstance(msg, HumanMessage):
                role = "user"

            elif isinstance(msg, AIMessage):
                # Ignore AI messages that only contain tool calls.
                if not extract_text(msg.content).strip():
                    continue

                role = "assistant"

            else:
                # Do not display ToolMessage objects.
                continue

            temp_messages.append({
                "role": role,
                "content": extract_text(msg.content)
            })

        st.session_state["message_history"] = temp_messages

        st.rerun()


# ============================================================
#                       4. MAIN CHAT UI
# ============================================================

st.title("🤖 Satwik's AI Chatbot")

st.caption("An AI chatbot powered by LangGraph, tools and SQLite.")


# --------------------- Display Chat History ------------------

for message in st.session_state["message_history"]:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# ----------------------- User Input --------------------------

user_input = st.chat_input("Ask me anything...")


if user_input:

    # Display user message
    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)


    # -------------------- Graph Configuration ----------------

    CONFIG = {
        "configurable": {
            "thread_id": st.session_state["thread_id"]
        },
        "metadata": {
            "thread_id": st.session_state["thread_id"]
        },
        "run_name": "chat_turn"
    }


    # ========================================================
    #                 5. AI RESPONSE STREAMING
    # ========================================================

    with st.chat_message("assistant"):

        status_holder = {
            "box": None
        }

        def ai_only_stream():

            for message_chunk, metadata in workflow.stream(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },
                config=CONFIG,
                stream_mode="messages"
            ):

                # ---------------- Tool Execution Status ----------------

                if isinstance(message_chunk, ToolMessage):

                    tool_name = message_chunk.name or "Tool"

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


                # ---------------- AI Token Streaming ----------------

                if isinstance(message_chunk, AIMessage):

                    # Ignore tool-call-only AI messages.
                    content = extract_text(message_chunk.content)

                    if content:
                        yield content


        # Stream the assistant response
        ai_message = st.write_stream(ai_only_stream())


        # ---------------- Finalize Tool Status ----------------

        if status_holder["box"] is not None:

            status_holder["box"].update(
                label="✅ Tool execution completed",
                state="complete",
                expanded=False
            )


    # ========================================================
    #                 6. SAVE ASSISTANT RESPONSE
    # ========================================================

    st.session_state["message_history"].append({
        "role": "assistant",
        "content": ai_message
    })


# ============================================================
#                       END OF FILE
# ============================================================

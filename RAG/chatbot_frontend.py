
import uuid
import hashlib

import streamlit as st
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    HumanMessage,
    ToolMessage,
)

from chatbot_backend import (
    chatbot,
    ingest_pdf,
    retrieve_all_threads,
    thread_document_metadata,
)


# ============================================================
#                    UTILITY FUNCTIONS
# ============================================================

def generate_thread_id() -> str:
    """Generate a unique conversation ID."""
    return uuid.uuid4().hex


def add_thread(thread_id: str) -> None:
    """Add a conversation thread if it does not already exist."""
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


def reset_chat() -> None:
    """Start a new conversation."""
    thread_id = generate_thread_id()

    st.session_state["thread_id"] = thread_id
    st.session_state["message_history"] = []

    add_thread(thread_id)


def load_conversation(thread_id: str) -> list:
    """Load conversation messages from LangGraph."""
    try:
        state = chatbot.get_state(
            config={
                "configurable": {
                    "thread_id": thread_id
                }
            }
        )

        return state.values.get("messages", [])

    except Exception as error:
        st.error(f"Unable to load conversation: {error}")
        return []


def format_messages(messages: list) -> list:
    """Convert LangChain messages into Streamlit message format."""
    formatted_messages = []

    for message in messages:

        if isinstance(message, HumanMessage):
            role = "user"

        elif isinstance(message, (AIMessage, AIMessageChunk)):
            role = "assistant"

        else:
            # Ignore tool messages in the visible chat history.
            continue

        formatted_messages.append({
            "role": role,
            "content": message.content
        })

    return formatted_messages


def get_pdf_hash(pdf_bytes: bytes) -> str:
    """Generate a unique hash for an uploaded PDF."""
    return hashlib.sha256(pdf_bytes).hexdigest()


def process_pdf(uploaded_pdf, thread_id: str) -> None:
    """Process and index an uploaded PDF for the current thread."""

    pdf_bytes = uploaded_pdf.getvalue()
    file_hash = get_pdf_hash(pdf_bytes)

    thread_docs = st.session_state["ingested_docs"].setdefault(
        thread_id, {}
    )

    if file_hash in thread_docs:
        st.sidebar.info("This PDF has already been processed.")
        return

    try:
        with st.sidebar.status(
            "Processing PDF...",
            expanded=True
        ) as status_box:

            summary = ingest_pdf(
                pdf_bytes,
                thread_id=thread_id,
                filename=uploaded_pdf.name,
            )

            thread_docs[file_hash] = {
                **summary,
                "filename": uploaded_pdf.name
            }

            status_box.update(
                label="PDF indexed successfully!",
                state="complete",
                expanded=False
            )

    except Exception as error:
        st.sidebar.error(f"PDF processing failed: {error}")


# ============================================================
#                 SESSION STATE INITIALIZATION
# ============================================================

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = retrieve_all_threads()

if "ingested_docs" not in st.session_state:
    st.session_state["ingested_docs"] = {}

add_thread(st.session_state["thread_id"])

thread_key = st.session_state["thread_id"]

thread_docs = st.session_state["ingested_docs"].setdefault(
    thread_key, {}
)


# ============================================================
#                       SIDEBAR UI
# ============================================================

st.sidebar.title("LangGraph PDF Chatbot")
st.sidebar.caption("AI-powered document assistant")

st.sidebar.markdown(
    f"**Current Thread:** `{thread_key[:12]}...`"
)

st.sidebar.divider()


# ------------------------- New Chat ---------------------------

if st.sidebar.button(
    "➕ New Chat",
    use_container_width=True
):
    reset_chat()
    st.rerun()


# ------------------------- PDF Upload -------------------------

st.sidebar.subheader("📄 Upload PDF")

uploaded_pdf = st.sidebar.file_uploader(
    "Choose a PDF document",
    type=["pdf"],
    help="Upload a PDF to chat with its contents."
)

if uploaded_pdf is not None:
    process_pdf(uploaded_pdf, thread_key)


# ---------------------- Uploaded Documents --------------------

st.sidebar.subheader("Indexed Documents")

if thread_docs:

    for document in thread_docs.values():

        st.sidebar.success(
            f"📄 {document.get('filename', 'PDF')}\n\n"
            f"Chunks: {document.get('chunks', 'N/A')} | "
            f"Pages: {document.get('documents', 'N/A')}"
        )

else:
    st.sidebar.info("No PDF indexed for this conversation.")


st.sidebar.divider()


# -------------------- Conversation History --------------------

st.sidebar.subheader("Past Conversations")

threads = list(reversed(st.session_state["chat_threads"]))

selected_thread = None

if not threads:
    st.sidebar.info("No previous conversations.")

else:
    for thread_id in threads:

        is_active = thread_id == thread_key

        button_label = (
            f"🟢 {thread_id[:12]}..."
            if is_active
            else f"💬 {thread_id[:12]}..."
        )

        if st.sidebar.button(
            button_label,
            key=f"thread_{thread_id}",
            use_container_width=True
        ):
            if not is_active:
                selected_thread = thread_id


# ============================================================
#                    MAIN CHAT INTERFACE
# ============================================================

st.title("🤖 Multi-Utility Chatbot")

st.caption(
    "Chat with your documents, search information, "
    "and use AI-powered tools."
)

st.divider()


# ---------------------- Display Messages ----------------------

for message in st.session_state["message_history"]:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# ============================================================
#                  HANDLE CONVERSATION SWITCH
# ============================================================

if selected_thread:

    st.session_state["thread_id"] = selected_thread

    messages = load_conversation(selected_thread)

    st.session_state["message_history"] = format_messages(
        messages
    )

    st.session_state["ingested_docs"].setdefault(
        selected_thread, {}
    )

    st.rerun()


# ============================================================
#                   USER INPUT AND RESPONSE
# ============================================================

user_input = st.chat_input(
    "Ask about your PDF or use the available tools..."
)

if user_input:

    # ---------------------- User Message ----------------------

    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)


    # -------------------- LangGraph Config --------------------

    config = {
        "configurable": {
            "thread_id": thread_key
        },
        "metadata": {
            "thread_id": thread_key
        },
        "run_name": "chat_turn"
    }


    # -------------------- Assistant Response ------------------

    with st.chat_message("assistant"):

        status_holder = {"box": None}

        def ai_only_stream():
            """Stream assistant responses and display tool activity."""

            for message_chunk, metadata in chatbot.stream(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },
                config=config,
                stream_mode="messages"
            ):

                # Display tool execution status
                if isinstance(message_chunk, ToolMessage):

                    tool_name = getattr(
                        message_chunk,
                        "name",
                        "tool"
                    ) or "tool"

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


                # Stream assistant response
                if isinstance(
                    message_chunk,
                    (AIMessage, AIMessageChunk)
                ):

                    content = message_chunk.content

                    if isinstance(content, str) and content:
                        yield content


        try:

            ai_message = st.write_stream(
                ai_only_stream()
            )

            # Mark tool execution as completed
            if status_holder["box"] is not None:

                status_holder["box"].update(
                    label="✅ Tool execution completed",
                    state="complete",
                    expanded=False
                )

            # Save assistant response
            st.session_state["message_history"].append({
                "role": "assistant",
                "content": ai_message
            })


            # ---------------- Document Metadata ----------------

            doc_meta = thread_document_metadata(thread_key)

            if doc_meta:

                st.caption(
                    f"📄 Document: {doc_meta.get('filename')} | "
                    f"Chunks: {doc_meta.get('chunks')} | "
                    f"Pages: {doc_meta.get('documents')}"
                )


        except Exception as error:

            st.error(
                f"Something went wrong while generating the response: {error}"
            )


# ============================================================
#                         FOOTER
# ============================================================

st.divider()

st.caption(
    "Powered by Streamlit, LangGraph, LangChain and Ollama."
)

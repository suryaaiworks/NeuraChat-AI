import datetime
import streamlit as st

def init_sessions():
    """
    Initializes session state structures for managing multiple chats.
    """
    if "sessions" not in st.session_state:
        st.session_state.sessions = {}
    if "current_session_id" not in st.session_state:
        st.session_state.current_session_id = None

def get_current_messages() -> list[dict]:
    """
    Returns messages for the currently active chat session.
    """
    init_sessions()
    cur_id = st.session_state.current_session_id
    if cur_id and cur_id in st.session_state.sessions:
        return st.session_state.sessions[cur_id]["messages"]
    return []

def create_new_session(title: str = "New Chat") -> str:
    """
    Spawns a new chat session and sets it as active.
    """
    init_sessions()
    session_id = datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")
    st.session_state.sessions[session_id] = {
        "id": session_id,
        "title": title,
        "messages": [],
        "created_at": datetime.datetime.now().isoformat()
    }
    st.session_state.current_session_id = session_id
    return session_id

def delete_session(session_id: str):
    """
    Removes a chat session from memory.
    """
    init_sessions()
    if session_id in st.session_state.sessions:
        del st.session_state.sessions[session_id]
        
    # If the deleted session was the current one, switch to another or clear
    if st.session_state.current_session_id == session_id:
        if st.session_state.sessions:
            st.session_state.current_session_id = list(st.session_state.sessions.keys())[0]
        else:
            st.session_state.current_session_id = None

def update_session_title_on_first_msg(session_id: str, first_msg: str):
    """
    Updates the session title dynamically using the first message contents.
    """
    init_sessions()
    if session_id in st.session_state.sessions:
        # Check if the title is still the default "New Chat"
        if st.session_state.sessions[session_id]["title"] == "New Chat":
            clean_msg = first_msg.strip()
            # Truncate and clean the title
            title = clean_msg[:24] + "..." if len(clean_msg) > 24 else clean_msg
            st.session_state.sessions[session_id]["title"] = title

def count_tokens_words(text: str) -> tuple[int, int]:
    """
    Counts words and estimates token count of a given string.
    """
    if not text:
        return 0, 0
    words = len(text.split())
    # Standard approximation: ~4 characters per token
    tokens = len(text) // 4
    # Ensure tokens is reasonable relative to words
    if tokens < words:
        tokens = int(words * 1.3)
    return words, max(tokens, 1)

def export_chat_to_text(messages: list[dict]) -> str:
    """
    Formats the conversation history into a structured plain text document.
    """
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    output = []
    output.append("=========================================")
    output.append("          NEURACHAT AI EXPORT            ")
    output.append(f"Exported on: {now_str}")
    output.append("=========================================\n")
    
    if not messages:
        output.append("No message history available.")
    else:
        for msg in messages:
            role = msg["role"].upper()
            timestamp = msg.get("timestamp", "")
            time_str = f" ({timestamp})" if timestamp else ""
            
            output.append(f"[{role}]{time_str}")
            output.append(msg["content"])
            output.append("-" * 41 + "\n")
            
    output.append("=========================================")
    output.append("Generated with NeuraChat AI (Local LLM Assistant)")
    output.append("=========================================")
    
    return "\n".join(output)

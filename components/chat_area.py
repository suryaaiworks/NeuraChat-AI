import urllib.parse
import streamlit as st
from utils.chat_manager import count_tokens_words, export_chat_to_text

def render_header():
    """
    Renders the main branded header card for NeuraChat AI.
    """
    st.markdown("""
    <div class="neurachat-header">
        <div class="header-title-container">
            <span style="font-size: 40px;">⚡</span>
            <div>
                <span class="header-logo-text">NeuraChat AI</span>
                <span class="header-badge">Local & Private</span>
            </div>
        </div>
        <div class="header-subtitle">
            Your Private AI Assistant powered by Local LLMs. Offline-first, high performance, and secure.
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_typing_indicator():
    """
    Renders the typing indicator animation while waiting for model responses.
    """
    return st.markdown("""
    <div class="typing-indicator" style="margin-top: 10px; margin-bottom: 20px;">
        <span></span>
        <span></span>
        <span></span>
        <span style="font-size: 13px; color: #94A3B8; margin-left: 6px; font-family: 'Inter', sans-serif;">NeuraChat AI is thinking...</span>
    </div>
    """, unsafe_allow_html=True)

def render_message_actions(content: str, timestamp: str, words: int, tokens: int, index: int):
    """
    Renders a footer bar for assistant messages containing:
    1. Timestamp
    2. Word and Token Counter
    3. Client-side Javascript Copy Button (runs without streamlit rerun)
    """
    # Safe encoding for JavaScript argument
    encoded_text = urllib.parse.quote(content)
    
    # Custom HTML for metadata and Copy Button
    meta_html = f"""
    <div class="message-meta">
        <div>
            <span>🕒 {timestamp}</span>
            <span style="margin: 0 8px; color: rgba(255,255,255,0.15);">|</span>
            <span>📊 {words} words ({tokens} tokens)</span>
        </div>
        <button class="copy-btn" id="copy-btn-{index}" onclick="
            navigator.clipboard.writeText(decodeURIComponent('{encoded_text}'));
            const btn = document.getElementById('copy-btn-{index}');
            btn.innerHTML = '✓ Copied';
            btn.style.color = '#22C55E';
            btn.style.borderColor = 'rgba(34, 197, 94, 0.3)';
            setTimeout(() => {{
                btn.innerHTML = '📋 Copy';
                btn.style.color = '#94A3B8';
                btn.style.borderColor = 'rgba(255, 255, 255, 0.1)';
            }}, 2000);
        ">📋 Copy</button>
    </div>
    """
    st.markdown(meta_html, unsafe_allow_html=True)

def render_chat_area(messages: list[dict]):
    """
    Renders the chat history messages, action bar (Download / Clear),
    and styling elements.
    """
    if not messages:
        # Welcome message when conversation is empty
        st.info("👋 Welcome to NeuraChat AI! Select a model in the sidebar and start chatting. Everything runs locally on your machine.")
        return

    # Top Action Bar for Chat management
    col1, col2 = st.columns([7, 3])
    with col2:
        # Export / Download Chat
        chat_text = export_chat_to_text(messages)
        st.download_button(
            label="📥 Download Chat (.txt)",
            data=chat_text,
            file_name=f"neurachat_export.txt",
            mime="text/plain",
            use_container_width=True,
            key="download_chat_btn"
        )
    with col1:
        # Clear Conversation
        if st.button("🗑️ Clear Conversation", key="clear_conv_btn"):
            st.session_state.sessions[st.session_state.current_session_id]["messages"] = []
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Render each message from history
    for idx, message in enumerate(messages):
        role = message["role"]
        content = message["content"]
        timestamp = message.get("timestamp", "")
        
        # Calculate stats dynamically if not saved previously
        words = message.get("words")
        tokens = message.get("tokens")
        if words is None or tokens is None:
            words, tokens = count_tokens_words(content)
            
        with st.chat_message(role):
            st.markdown(content)
            
            # Show metadata & actions
            if role == "assistant":
                render_message_actions(content, timestamp, words, tokens, idx)
            else:
                # Simple timestamp for user message
                st.markdown(f"""
                <div class="message-meta" style="justify-content: flex-start;">
                    <span>🕒 {timestamp}</span>
                </div>
                """, unsafe_allow_html=True)

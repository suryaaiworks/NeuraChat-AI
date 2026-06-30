import datetime
import streamlit as st

# 1. Page Config
st.set_page_config(
    page_title="NeuraChat AI - Private Local Assistant",
    page_icon="🤖",
    layout="centered"
)

# 2. Imports after set_page_config
from components.custom_css import inject_custom_css
from components.sidebar import render_sidebar
from components.chat_area import render_header, render_chat_area, render_typing_indicator
from utils.ollama_client import check_ollama_running, stream_chat_response
from utils.chat_manager import (
    init_sessions,
    get_current_messages,
    create_new_session,
    update_session_title_on_first_msg,
    count_tokens_words
)

# 3. Inject CSS Theme Overrides
inject_custom_css()

# 4. Check Ollama Status
if not check_ollama_running():
    render_header()
    st.error("### 🔌 NeuraChat AI cannot connect to local Ollama server")
    st.markdown("""
    NeuraChat AI runs models locally on your machine via **Ollama**. It seems Ollama is not currently running, or is running on a custom port.
    
    #### 🚀 How to start Ollama:
    1. **Install Ollama** (if you haven't already): Download from [ollama.com](https://ollama.com).
    2. **Run Ollama**:
       - **Windows/Mac**: Open the Ollama application from your system tray/applications folder.
       - **Linux/Terminal**: Run the following command in your terminal:
         ```bash
         ollama serve
         ```
    3. **Pull a Model**: Download a local LLM (e.g. Gemma 3 4B or Qwen 3 8B) by running:
       ```bash
       ollama pull gemma3:4b
       ```
    
    Once Ollama is running, refresh this page to begin.
    """, unsafe_allow_html=True)
    st.stop()

# 5. Initialize Chat Sessions
init_sessions()

# If no active session, create one
if not st.session_state.current_session_id:
    create_new_session()

# 6. Render Sidebar (Model select, New Chat, Parameters)
render_sidebar()

# 7. Render Header
render_header()

# 8. Render Chat Area
messages = get_current_messages()
render_chat_area(messages)

# 9. Check if Assistant Response is needed (Last message is from user)
if messages and messages[-1]["role"] == "user":
    with st.chat_message("assistant"):
        # Placeholders for progress indicator and text stream
        indicator_placeholder = st.empty()
        with indicator_placeholder:
            render_typing_indicator()
            
        response_placeholder = st.empty()
        
        try:
            full_response = ""
            model = st.session_state.selected_model
            temp = st.session_state.temperature
            system_prompt = st.session_state.system_prompt
            
            # Start streaming response
            stream_generator = stream_chat_response(
                model=model,
                messages=messages,
                temperature=temp,
                system_prompt=system_prompt
            )
            
            first_chunk = True
            for chunk in stream_generator:
                if first_chunk:
                    indicator_placeholder.empty()
                    first_chunk = False
                full_response += chunk
                response_placeholder.markdown(full_response + "▌")
                
            indicator_placeholder.empty()
            response_placeholder.markdown(full_response)
            
            # Save Assistant response to session state
            ast_timestamp = datetime.datetime.now().strftime("%I:%M %p")
            ast_words, ast_tokens = count_tokens_words(full_response)
            messages.append({
                "role": "assistant",
                "content": full_response,
                "timestamp": ast_timestamp,
                "words": ast_words,
                "tokens": ast_tokens
            })
            
            # Refresh to show final formatted message with copy action and statistics
            st.rerun()
            
        except Exception as e:
            indicator_placeholder.empty()
            err_msg = str(e)
            response_placeholder.error(err_msg)
            
            # Save error as assistant response
            ast_timestamp = datetime.datetime.now().strftime("%I:%M %p")
            messages.append({
                "role": "assistant",
                "content": f"⚠️ Error: {err_msg}",
                "timestamp": ast_timestamp,
                "words": 0,
                "tokens": 0
            })
            # st.rerun() not needed here so user can see it compile or error out

# 10. Capture Chat Input
if user_prompt := st.chat_input("Ask NeuraChat AI anything..."):
    # Create user message dictionary
    timestamp = datetime.datetime.now().strftime("%I:%M %p")
    words, tokens = count_tokens_words(user_prompt)
    
    # Save user message
    messages.append({
        "role": "user",
        "content": user_prompt,
        "timestamp": timestamp,
        "words": words,
        "tokens": tokens
    })
    
    # Update title dynamically if it's the first message in this chat
    update_session_title_on_first_msg(st.session_state.current_session_id, user_prompt)
    
    # Rerun to show user message and trigger generation
    st.rerun()

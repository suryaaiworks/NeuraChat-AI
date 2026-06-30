import streamlit as st
from utils.ollama_client import get_available_models
from utils.chat_manager import create_new_session, delete_session

def render_sidebar():
    """
    Renders the sidebar interface containing:
    1. Branding Logo
    2. Dynamic Ollama Model Selector
    3. Session/Conversation Manager (Active Session Select, New Chat, Delete Chat)
    4. Settings (Temperature, System Prompt)
    """
    with st.sidebar:
        # 1. Logo and Branding Header
        st.markdown("""
        <div class="sidebar-logo">
            <span style="font-size: 26px;">🤖</span>
            <span class="sidebar-logo-title">NeuraChat <span class="sidebar-logo-accent">AI</span></span>
        </div>
        """, unsafe_allow_html=True)
        
        # 2. Session Management
        st.subheader("💬 Conversations")
        
        # Initialize sessions if not done
        if "sessions" not in st.session_state or not st.session_state.sessions:
            # Create default first session
            create_new_session()
            
        sessions = st.session_state.sessions
        session_ids = list(sessions.keys())
        
        # Dropdown to select active chat
        selected_index = 0
        if st.session_state.current_session_id in session_ids:
            selected_index = session_ids.index(st.session_state.current_session_id)
            
        selected_sid = st.selectbox(
            "Select Chat Session",
            options=session_ids,
            format_func=lambda x: sessions[x]["title"],
            index=selected_index,
            key="chat_session_selector"
        )
        
        if selected_sid != st.session_state.current_session_id:
            st.session_state.current_session_id = selected_sid
            st.rerun()
            
        # Session Action Buttons in a columns layout
        col1, col2 = st.columns(2)
        with col1:
            if st.button("➕ New Chat", key="new_chat_btn", use_container_width=True):
                create_new_session()
                st.rerun()
        with col2:
            if st.button("🗑️ Delete Chat", key="delete_chat_btn", use_container_width=True):
                # Delete current and switch to another
                delete_session(st.session_state.current_session_id)
                # If all deleted, chat_manager handles setting it to None. 
                # If None, app.py will create a new session
                st.rerun()
                
        st.markdown("---")
        
        # 3. Model Selector (Auto-detect installed Ollama models)
        st.subheader("🤖 Model Settings")
        
        installed_models = get_available_models()
        
        # Fallback to standard models if none detected (Ollama offline/just started)
        default_models = ["llama3.2", "mistral", "gemma2", "qwen2.5", "llama3.1", "qwen2.5:3b"]
        
        if installed_models:
            model_options = installed_models
            model_help = "Auto-detected models currently installed in Ollama."
        else:
            model_options = default_models
            model_help = "Ollama connection offline or no local models found. Showing standard fallback options."
            
        # Ensure we have a valid index
        current_model = st.session_state.get("selected_model", model_options[0])
        model_index = 0
        if current_model in model_options:
            model_index = model_options.index(current_model)
        elif len(model_options) > 0:
            model_index = 0
            
        selected_model = st.selectbox(
            "Choose Model",
            options=model_options,
            index=model_index,
            help=model_help,
            key="model_selector_dropdown"
        )
        
        # Store in session state
        st.session_state.selected_model = selected_model
        
        # 4. Parameters
        temperature = st.slider(
            "Temperature / Creativity",
            min_value=0.0,
            max_value=1.0,
            value=st.session_state.get("temperature", 0.7),
            step=0.1,
            help="Low values (e.g. 0.2) yield focused & robotic text; high values (e.g. 0.9) yield creative outputs.",
            key="temp_slider"
        )
        st.session_state.temperature = temperature
        
        system_prompt = st.text_area(
            "System Prompt",
            value=st.session_state.get(
                "system_prompt",
                "You are a helpful AI assistant. Explain concepts clearly and simply. When useful, respond with examples."
            ),
            height=120,
            help="Instructions guiding the character and guardrails of the AI model.",
            key="sys_prompt_input"
        )
        st.session_state.system_prompt = system_prompt
        
        st.markdown("---")
        
        # Branding footer details
        st.markdown("""
        <div style="font-size: 11px; color: #64748B; text-align: center; margin-top: 10px;">
            <p><strong>NeuraChat AI</strong> v1.0.0</p>
            <p>100% Offline & Private</p>
            <a href="https://ollama.com" target="_blank" style="color: #3B82F6; text-decoration: none;">Powered by Ollama</a>
        </div>
        """, unsafe_allow_html=True)

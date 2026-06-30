import streamlit as st

def inject_custom_css():
    """
    Injects custom CSS to style the app with a premium, modern dark theme.
    Colors used:
    - Primary: #2563EB (Royal Blue)
    - Accent: #22C55E (Emerald Green)
    - Backgrounds: slate dark colors (#0F172A, #1E293B)
    """
    st.markdown("""
    <style>
    /* Google Fonts import */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');
    
    /* Main container and typography */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #0F172A !important;
        color: #F8FAFC !important;
    }
    
    .block-container {
        max-width: 900px;
        padding-top: 3rem;
        padding-bottom: 5rem;
    }
    
    /* Premium Title Header */
    .neurachat-header {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border: 1px solid rgba(37, 99, 235, 0.2);
        border-radius: 20px;
        padding: 30px;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
        position: relative;
        overflow: hidden;
    }
    
    .neurachat-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(37, 99, 235, 0.08) 0%, transparent 70%);
        pointer-events: none;
    }
    
    .header-title-container {
        display: flex;
        align-items: center;
        gap: 15px;
    }
    
    .header-logo-text {
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -0.5px;
        background: linear-gradient(to right, #3B82F6, #22C55E);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .header-subtitle {
        font-size: 16px;
        color: #94A3B8;
        margin-top: 8px;
        font-weight: 400;
    }
    
    .header-badge {
        display: inline-block;
        background-color: rgba(34, 197, 94, 0.1);
        color: #22C55E;
        border: 1px solid rgba(34, 197, 94, 0.2);
        padding: 4px 10px;
        border-radius: 50px;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 10px;
    }

    /* Message styling container */
    .message-meta {
        font-size: 12px;
        color: #64748B;
        margin-top: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        width: 100%;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        padding-top: 6px;
    }

    /* Client copy response style */
    .copy-btn {
        background-color: transparent;
        color: #94A3B8;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 6px;
        padding: 2px 8px;
        font-size: 11px;
        cursor: pointer;
        transition: all 0.2s ease;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .copy-btn:hover {
        background-color: rgba(37, 99, 235, 0.1);
        color: #3B82F6;
        border-color: rgba(37, 99, 235, 0.3);
    }
    
    /* Code blocks formatting */
    code {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 14px !important;
    }
    
    /* Typing indicator animation */
    .typing-indicator {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        padding: 10px 15px;
        background-color: #1E293B;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        width: fit-content;
    }
    
    .typing-indicator span {
        height: 8px;
        width: 8px;
        background-color: #22C55E;
        border-radius: 50%;
        display: inline-block;
        animation: bounce 1.4s infinite ease-in-out both;
    }
    
    .typing-indicator span:nth-child(1) { animation-delay: -0.32s; }
    .typing-indicator span:nth-child(2) { animation-delay: -0.16s; }
    
    @keyframes bounce {
        0%, 80%, 100% { transform: scale(0); opacity: 0.3; }
        40% { transform: scale(1.0); opacity: 1; }
    }
    
    /* Sidebar enhancements */
    [data-testid="stSidebar"] {
        background-color: #0B0F19 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        padding-bottom: 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        margin-bottom: 20px;
    }
    
    .sidebar-logo-title {
        font-size: 22px;
        font-weight: 800;
        color: #F8FAFC;
        letter-spacing: -0.5px;
    }
    
    .sidebar-logo-accent {
        color: #3B82F6;
    }
    
    /* Action buttons in sidebar */
    .sidebar-action-btn button {
        width: 100%;
        border-radius: 10px;
        padding: 8px 16px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    
    /* Input field customizations */
    .stTextInput input, .stTextArea textarea {
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        background-color: #1E293B !important;
        color: #F8FAFC !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #2563EB !important;
        box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.2) !important;
    }
    
    /* Custom divider */
    hr {
        border-color: rgba(255, 255, 255, 0.08) !important;
    }
    
    /* Alert cards custom styles */
    .stAlert {
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    </style>
    """, unsafe_allow_html=True)

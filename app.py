import streamlit as st
import requests

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Interviewer Pro", page_icon="🤖", layout="wide")

# --- CUSTOM CSS FOR PROFESSIONAL LOOK ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stChatMessage { border-radius: 15px; border: 1px solid #e0e0e0; margin-bottom: 10px; }
    .stSidebar { background-color: #ffffff; border-right: 1px solid #e0e0e0; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR: SETTINGS & DATASET ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3858/3858721.png", width=80)
    st.title("Interview Settings")
    st.divider()
    
    selected_role = st.selectbox(
        "Target Role",
        ["Data Scientist", "Data Analyst", "Machine Learning Engineer"],
        index=0
    )
    
    difficulty = st.select_slider(
        "Difficulty Level",
        options=["Junior", "Mid-Level", "Senior"]
    )
    
    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
# --- ADD IT HERE ---
    st.sidebar.markdown("---") # Adds a thin line
    st.sidebar.success("Ollama Engine: Connected")
    
# --- MAIN CHAT INTERFACE ---
st.title(f"🤖 {selected_role} Interview Simulation")
st.caption(f"Currently simulating a {difficulty} level technical round | Powered by Llama 3")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Type your response here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call your FastAPI Backend
    try:
        response = requests.post("http://localhost:8000/ask", json={
            "history": st.session_state.messages,
            "message": prompt,
            "role": selected_role
        })
        ai_response = response.json().get("response")
        
        with st.chat_message("assistant"):
            st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})
        
    except Exception as e:
        st.error("Failed to connect to backend. Is FastAPI running?")
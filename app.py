
import streamlit as st
import base64
from pathlib import Path

from chatbot import get_bot_response
from config import APP_NAME, APP_TAGLINE, MEDICAL_DISCLAIMER

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="HealthMate AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# BACKGROUND IMAGE
# ==================================================

image_path = Path("assets/healthmate_background.png")

if image_path.exists():
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()

    background = f"data:image/png;base64,{encoded_image}"
else:
    background = ""

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(f"""
<style>

.stApp {{
    background-image:
        linear-gradient(
            rgba(3, 12, 27, 0.82),
            rgba(3, 12, 27, 0.90)
        ),
        url("{background}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

.block-container {{
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

.hero {{
    background: rgba(5, 23, 43, 0.82);
    border: 1px solid rgba(0, 217, 255, 0.4);
    border-radius: 20px;
    padding: 28px 15px;
    text-align: center;
    box-shadow: 0 0 25px rgba(0, 217, 255, 0.15);
}}

.hero h1 {{
    color: #00D9FF;
    font-size: 43px;
    font-weight: 800;
    margin-bottom: 8px;
}}

.hero p {{
    color: #EAF4FF;
    font-size: 15px;
}}

.section-title {{
    color: #00D9FF;
    font-size: 23px;
    font-weight: 750;
}}

div[data-testid="stChatMessage"] {{
    background: rgba(10, 35, 58, 0.90);
    border: 1px solid rgba(0, 217, 255, 0.22);
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
}}

div[data-testid="stChatInput"] {{
    background: rgba(8, 25, 43, 0.95);
    border: 1px solid #00D9FF;
    border-radius: 14px;
}}

[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #102A43, #071321);
    border-right: 1px solid rgba(0, 217, 255, 0.3);
}}

[data-testid="stSidebar"] * {{
    color: #EAF4FF;
}}

.stButton > button {{
    background: linear-gradient(90deg, #087FAD, #00BFEA);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    width: 100%;
    min-height: 42px;
    transition: 0.25s ease;
}}

.stButton > button:hover {{
    border: 1px solid #00D9FF;
    box-shadow: 0 0 12px rgba(0, 217, 255, 0.4);
}}

.disclaimer {{
    background: rgba(12, 35, 55, 0.92);
    border: 1px solid rgba(0, 217, 255, 0.25);
    border-radius: 12px;
    padding: 15px;
    color: #DCEBFA;
    font-size: 13px;
    margin-top: 20px;
}}

.footer {{
    text-align: center;
    padding: 22px 10px;
    margin-top: 25px;
    border-top: 1px solid rgba(0, 217, 255, 0.3);
    color: #A0B0C5;
    font-size: 13px;
}}

.footer span {{
    color: #00D9FF;
    font-weight: 800;
    letter-spacing: 1px;
}}

</style>
""", unsafe_allow_html=True)

# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": """
👋 **Welcome to HealthMate AI!**

I'm your healthcare information assistant.

You can ask me about symptoms, nutrition, fitness,
hydration, wellness and more.

**How can I help you today?**
"""
        }
    ]

if "quick_question" not in st.session_state:
    st.session_state.quick_question = None

# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🏥 HealthMate AI")

    st.caption("YOUR HEALTHCARE INFORMATION ASSISTANT")

    st.divider()

    st.markdown("### 📚 HEALTH CATEGORIES")

    categories = [
        "🌡️ Symptoms & Conditions",
        "💊 General Medicine Information",
        "🚑 First Aid & Safety",
        "🥗 Nutrition & Diet",
        "💧 Hydration",
        "🏃 Fitness & Exercise",
        "😴 Sleep & Wellness",
        "🧠 Mental Wellness",
        "🧼 Hygiene & Prevention",
        "👶 Child Health",
        "👩 Women's Health"
    ]

    for category in categories:
        st.markdown(f"- {category}")

    st.divider()

    if st.button("🗑️ CLEAR CHAT", key="sidebar_clear"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "👋 Welcome back to HealthMate AI! How can I help you today?"
            }
        ]
        st.session_state.quick_question = None
        st.rerun()

    st.caption("HEALTHCARE • TECHNOLOGY • WELLNESS")

# ==================================================
# HERO SECTION
# ==================================================

st.markdown("""
<div class="hero">
    <h1>🏥 HealthMate AI</h1>
    <p>YOUR AI-POWERED HEALTHCARE INFORMATION ASSISTANT</p>
    <p>Better Health • Better Knowledge • Better Life</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown(
    '<div class="section-title">💬 Healthcare Chat Assistant</div>',
    unsafe_allow_html=True
)

st.caption("Ask questions and explore general healthcare information.")

# ==================================================
# QUICK QUESTIONS
# ==================================================

st.markdown("#### 💡 Suggested Questions")

quick_questions = [
    "What is fever?",
    "How can I improve my sleep?",
    "What is healthy nutrition?",
    "How can I stay hydrated?",
    "Tell me about diabetes.",
    "What is first aid?"
]

columns = st.columns(3)

for index, question in enumerate(quick_questions):

    with columns[index % 3]:

        if st.button(question, key=f"quick_{index}"):
            st.session_state.quick_question = question

# ==================================================
# DISPLAY CHAT HISTORY
# ==================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==================================================
# CHAT INPUT AND RESPONSE
# ==================================================

user_input = st.chat_input("💬 Type your healthcare question here...")

if st.session_state.quick_question:
    user_input = st.session_state.quick_question
    st.session_state.quick_question = None

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    response = get_bot_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.markdown(response)

# ==================================================
# MEDICAL DISCLAIMER
# ==================================================

st.markdown(
    f'<div class="disclaimer">⚠️ <b>MEDICAL DISCLAIMER</b><br>{MEDICAL_DISCLAIMER}</div>',
    unsafe_allow_html=True
)

# ==================================================
# DEVELOPER FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    DEVELOPED WITH ❤️ BY
    <br>
    <span>PRATIDNYA WAKSHE</span>
    <br><br>
    HEALTHMATE AI | HEALTHCARE INFORMATION ASSISTANT
</div>
""", unsafe_allow_html=True)


import streamlit as st

try:
    from .dialogue_manager import DialogueManager
except ImportError:
    from dialogue_manager import DialogueManager


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ZenithMart | Zara Assistant",
    page_icon="🛍️",
    layout="centered"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #f5f7f6;
    }

    .main-title {
        text-align: center;
        color: #176b52;
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #64748b;
        font-size: 15px;
        margin-top: 5px;
    }

    .status {
        text-align: center;
        color: #16834a;
        font-size: 13px;
        margin-bottom: 20px;
    }

    .welcome {
        background-color: #e6f2ed;
        border-left: 5px solid #176b52;
        padding: 15px;
        border-radius: 8px;
        color: #173d30;
        margin-bottom: 20px;
    }

    [data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 10px;
        margin-bottom: 12px;
    }

    [data-testid="stChatInput"] {
        border-radius: 12px;
    }

    div.stButton > button {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "bot" not in st.session_state:
    st.session_state.bot = DialogueManager()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to ZenithMart. "
                "I'm Zara, your shopping assistant. "
                "How can I help you today?"
            )
        }
    ]


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🛍️ ZenithMart</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Zara - Your Shopping Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="status">● Local Demo Assistant</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("🛍️ ZenithMart")
    st.subheader("Meet Zara!")

    st.write(
        "Your e-commerce assistant for "
        "shopping-related questions."
    )

    st.divider()

    st.subheader("I can help you with:")

    st.markdown("""
    - 📦 Order tracking
    - ❌ Order cancellation
    - 🚚 Shipping information
    - 🔄 Returns and refunds
    - 💳 Payment information
    - 🛒 Product categories
    - 📧 Customer support
    """)

    st.divider()

    st.caption("Powered by a rule-based inference engine.")

    if st.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.bot = DialogueManager()

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Welcome to ZenithMart. "
                    "I'm Zara, your shopping assistant. "
                    "How can I help you today?"
                )
            }
        ]

        st.rerun()


# --------------------------------------------------
# WELCOME INFORMATION
# --------------------------------------------------

st.markdown("""
<div class="welcome">
    <strong>Welcome to ZenithMart!</strong><br>
    I'm Zara. Ask me about your orders, shipping,
    returns, payments, products, or customer support.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DISPLAY CONVERSATION
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":
            st.markdown("**Zara**")

        st.markdown(message["content"])


# --------------------------------------------------
# CHAT INPUT AND RESPONSE
# --------------------------------------------------

user_input = st.chat_input(
    "Ask Zara something about ZenithMart..."
)

if user_input:

    # Display and save customer message.
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get response from the existing dialogue manager.
    response = st.session_state.bot.get_response(user_input)

    # Save assistant response.
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Refresh the page to display both messages.
    st.rerun()

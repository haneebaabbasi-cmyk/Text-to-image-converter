import streamlit as st
import os
from huggingface_hub import InferenceClient
from PIL import Image
from dotenv import load_dotenv
import io

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="🎨 AI Image Chatbot",
    page_icon="✨",
    layout="centered"
)

# Custom Styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stTextInput > div > div > input {
        border-radius: 10px;
    }
    .stButton > button {
        border-radius: 20px;
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton > button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    .status-box {
        padding: 20px;
        border-radius: 15px;
        background: rgba(255, 255, 255, 0.05);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎨 AI Image Chatbot")
st.markdown("Enter a description below, and I'll generate an image for you using **Stable Diffusion**.")

# Sidebar for Token and Model Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    hf_token = st.text_input("Hugging Face Token", 
                             value=os.getenv("HF_TOKEN", ""), 
                             type="password",
                             help="Get your token from huggingface.co/settings/tokens")
    
    model_id = st.selectbox("Select Model", [
        "black-forest-labs/FLUX.1-schnell",
        "black-forest-labs/FLUX.1-dev",
        "stabilityai/stable-diffusion-xl-base-1.0",
        "runwayml/stable-diffusion-v1-5",
        "prompthero/openjourney"
    ])
    
    st.info("💡 Tip: Use descriptive prompts for better results!")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "content" in message:
            st.markdown(message["content"])
        if "image" in message:
            st.image(message["image"])

# Input for prompt
if prompt := st.chat_input("What would you like to see?"):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate image
    if not hf_token:
        st.error("⚠️ Please provide a Hugging Face Token in the sidebar!")
    else:
        with st.chat_message("assistant"):
            with st.spinner("🎨 Crafting your masterpiece..."):
                try:
                    client = InferenceClient(token=hf_token)
                    image = client.text_to_image(
                        model=model_id,
                        prompt=prompt,
                        width=512,
                        height=512
                    )
                    
                    # Display the image
                    st.image(image, caption=f"Generated for: {prompt}")
                    
                    # Store in history
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": f"Here is your image for: *{prompt}*",
                        "image": image
                    })
                    
                except Exception as e:
                    error_msg = str(e)
                    if "401" in error_msg:
                        st.error("🔑 Authentication failed. Check your token.")
                    elif "503" in error_msg:
                        st.warning("⏳ Model is loading/busy. Please try again in 30 seconds.")
                    else:
                        st.error(f"❌ Error: {error_msg}")
                    
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": f"Sorry, I ran into an error: {error_msg}"
                    })

st.divider()
st.caption("Powered by Hugging Face Inference API")

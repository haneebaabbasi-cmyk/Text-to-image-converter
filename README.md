# 🎨 Text-to-Image Chatbot (Hugging Face)

A clean and interactive Python project to generate images from text prompts using Hugging Face's Stable Diffusion models.

## 🚀 Features
- **Fast Generation**: Uses Hugging Face Inference API.
- **Interactive UI**: Built-in Streamlit interface for a chatbot experience.
- **Robust Error Handling**: Clear feedback for missing tokens or network issues.

---

## 🛠️ Setup Instructions

### 1. Configure your Hugging Face Token
You need a Hugging Face API token. 
1. Go to [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).
2. Create a new token (Role: Read).
3. Create a file named `.env` in this directory and add your token:
   ```env
   HF_TOKEN=hf_your_actual_token_here
   ```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
You have two ways to run the project:

#### Option A: Interactive Web UI (Recommended)
```bash
streamlit run app.py
```

#### Option B: Simple CLI
```bash
python generate_image.py
```

---

## 📂 Project Structure
- `app.py`: The modern Streamlit web interface.
- `generate_image.py`: CLI-based generation script.
- `requirements.txt`: Python package dependencies.
- `.env.example`: Template for your environment variables.

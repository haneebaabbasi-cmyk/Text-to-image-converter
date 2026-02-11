import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# -----------------------------
# 1. Ask user for prompt
# -----------------------------
prompt = input("Enter your image prompt: ")

# -----------------------------
# 2. Initialize Hugging Face client
# -----------------------------
hf_token = os.getenv("HF_TOKEN")
if not hf_token:
    print("⚠️  HF_TOKEN not found in environment variables or .env file.")
    import getpass
    hf_token = getpass.getpass("Please paste your Hugging Face Token (input will be hidden): ").strip()

client = InferenceClient(token=hf_token)

# -----------------------------
# 3. Generate image
# -----------------------------
print(f"🎨 Generating image for: '{prompt}'...")
try:
    # Using a newer and highly available model
    # Note: 'black-forest-labs/FLUX.1-schnell' is very reliable on the free API
    result = client.text_to_image(
        model="black-forest-labs/FLUX.1-schnell",
        prompt=prompt,
        # Some newer models don't need these parameters or handle them differently
    )
except Exception as e:
    import traceback
    print(f"\n❌ ERROR GENERATING IMAGE")
    print("-" * 30)
    print(f"Error Type: {type(e).__name__}")
    print(f"Message: {str(e)}")
    
    if "401" in str(e):
        print("\n👉 AUTHENTICATION FAILED: Your token is either invalid or missing permissions.")
        print("   Make sure you copied the FULL token starting with 'hf_'.")
    elif "503" in str(e):
        print("\n👉 MODEL OVERLOADED: The Hugging Face server is busy. Wait 1 minute and try again.")
    elif "404" in str(e):
        print("\n👉 MODEL NOT FOUND: The model ID might be wrong or the model was deleted.")
    
    print("\n--- FULL DEBUG INFO (for developer) ---")
    traceback.print_exc()
    print("-" * 30)
    exit(1)

# -----------------------------
# 4. Save image
# -----------------------------
filename = "generated.png"
result.save(filename)

print(f"✅ Image saved as {filename}")

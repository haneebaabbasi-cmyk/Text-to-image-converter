import sys

def check_package(name):
    try:
        __import__(name.replace('-', '_'))
        print(f"✅ {name} found")
        return True
    except ImportError:
        print(f"❌ {name} missing")
        return False

print("--- Dependency Check ---")
packages = [
    "huggingface_hub",
    "PIL",
    "dotenv",
    "streamlit",
    "diffusers",
    "transformers",
    "torch"
]

all_found = True
for pkg in packages:
    if not check_package(pkg):
        all_found = False

if all_found:
    print("\n👍 All dependencies are installed!")
else:
    print("\n⚠️  Some dependencies are missing. Run: pip install -r requirements.txt")

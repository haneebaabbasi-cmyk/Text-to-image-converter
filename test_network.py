import requests
try:
    r = requests.get("https://huggingface.co/api/models/runwayml/stable-diffusion-v1-5")
    print(f"Status: {r.status_code}")
    if r.status_code == 200:
        print("Model info found successfully")
    else:
        print(f"Error fetching model info: {r.text}")
except Exception as e:
    print(f"Network error: {e}")

from huggingface_hub.inference._providers import _get_provider_mapping
import sys

model_id = "runwayml/stable-diffusion-v1-5"
task = "text-to-image"

try:
    mapping = _get_provider_mapping(model=model_id, task=task)
    print(f"Mapping for {model_id}: {mapping}")
    if not mapping:
        print("❌ Provider mapping is empty!")
except Exception as e:
    print(f"❌ Error getting mapping: {e}")

model_id = "black-forest-labs/FLUX.1-schnell"
try:
    mapping = _get_provider_mapping(model=model_id, task=task)
    print(f"Mapping for {model_id}: {mapping}")
except Exception as e:
    print(f"❌ Error getting mapping: {e}")


import os
from dotenv import load_dotenv
from openai import OpenAI
from anthropic import Anthropic

load_dotenv()

print("=" * 60)
print("AVAILABLE OPENAI MODELS")
print("=" * 60)

try:
    openai_client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    models = openai_client.models.list()

    for model in sorted(models.data, key=lambda m: m.id):
        print(model.id)

except Exception as e:
    print(f"OpenAI error: {e}")

print("\n" + "=" * 60)
print("AVAILABLE ANTHROPIC MODELS")
print("=" * 60)

try:
    anthropic_client = Anthropic(
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )

    models = anthropic_client.models.list()

    for model in models:
        print(model.id)

except Exception as e:
    print(f"Anthropic error: {e}")

print("=" * 60)

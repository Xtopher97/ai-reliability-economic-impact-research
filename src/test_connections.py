
import os
from dotenv import load_dotenv
from openai import OpenAI
from anthropic import Anthropic

load_dotenv()

print("=" * 50)
print("AI RELIABILITY RESEARCH - CONNECTION TEST")
print("=" * 50)

# Test OpenAI
try:
    openai_client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    models = openai_client.models.list()

    print("[SUCCESS] OpenAI API connected.")

except Exception as e:
    print(f"[FAILED] OpenAI: {e}")


# Test Anthropic
try:
    anthropic_client = Anthropic(
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )

    models = anthropic_client.models.list()

    print("[SUCCESS] Anthropic API connected.")

except Exception as e:
    print(f"[FAILED] Anthropic: {e}")

print("=" * 50)

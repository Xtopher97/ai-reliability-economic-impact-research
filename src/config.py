
import os
from pathlib import Path
from dotenv import load_dotenv

# Project directories
ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")

DATA_DIR = ROOT_DIR / "data"
PROMPTS_DIR = ROOT_DIR / "prompts"
RESULTS_DIR = ROOT_DIR / "results"
FIGURES_DIR = ROOT_DIR / "figures"
PAPER_DIR = ROOT_DIR / "paper"

# API credentials
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Research models
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")

ANTHROPIC_MODEL = os.getenv(
    "ANTHROPIC_MODEL",
    "claude-sonnet-5-5"
)

# Experimental settings
RESEARCH_SEED = int(os.getenv("RESEARCH_SEED", "42"))

REPETITIONS = int(
    os.getenv("RESEARCH_REPETITIONS", "3")
)

MAX_OUTPUT_TOKENS = int(
    os.getenv("MAX_OUTPUT_TOKENS", "2000")
)

PILOT_TASKS = int(os.getenv("PILOT_TASKS", "5"))

MAX_API_BUDGET_USD = float(
    os.getenv("MAX_API_BUDGET_USD", "20")
)

# Dataset configuration
TASK_CATEGORIES = [
    "business_calculations",
    "data_classification",
    "document_summarization",
    "data_inconsistency_detection",
    "business_decision_support"
]

DIFFICULTY_LEVELS = [
    "easy",
    "medium",
    "hard"
]

PROMPT_CONDITIONS = [
    "basic",
    "structured"
]

TASKS_PER_CATEGORY = 10

TOTAL_TASKS = (
    len(TASK_CATEGORIES) * TASKS_PER_CATEGORY
)

MODELS = {
    "openai": OPENAI_MODEL,
    "anthropic": ANTHROPIC_MODEL
}

TOTAL_EVALUATIONS = (
    TOTAL_TASKS
    * len(MODELS)
    * len(PROMPT_CONDITIONS)
    * REPETITIONS
)

# Create required directories
for directory in [
    DATA_DIR,
    PROMPTS_DIR,
    RESULTS_DIR,
    FIGURES_DIR,
    PAPER_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":

    print("=" * 60)
    print("AI RELIABILITY RESEARCH CONFIGURATION")
    print("=" * 60)

    print(f"OpenAI model: {OPENAI_MODEL}")
    print(f"Anthropic model: {ANTHROPIC_MODEL}")
    print(f"Research seed: {RESEARCH_SEED}")
    print(f"Task categories: {len(TASK_CATEGORIES)}")
    print(f"Total tasks: {TOTAL_TASKS}")
    print(f"Prompt conditions: {len(PROMPT_CONDITIONS)}")
    print(f"Repetitions: {REPETITIONS}")
    print(f"Total evaluations: {TOTAL_EVALUATIONS}")
    print(f"Pilot tasks: {PILOT_TASKS}")
    print(f"API budget: ${MAX_API_BUDGET_USD:.2f} USD")

    print("=" * 60)

import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing.")

RESUMES_PATH = PROJECT_ROOT / "data" / "resumes"
GROUND_TRUTH_PATH = PROJECT_ROOT / "evaluation" / "ground_truth.json"
PREDICTIONS_PATH = PROJECT_ROOT / "evaluation" / "predictions.json"
ANSWER_MODEL = "openai/gpt-oss-120b"
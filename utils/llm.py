import os

from dotenv import load_dotenv
from openai import OpenAI


# ----------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------

load_dotenv()


# ----------------------------------------------------
# Default Model
# ----------------------------------------------------

DEFAULT_MODEL = "openrouter/free"


# ----------------------------------------------------
# Create OpenRouter Client
# ----------------------------------------------------

_client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def get_client():
    """
    Returns a singleton OpenAI/OpenRouter client.
    """

    return _client


def get_model():
    """
    Returns the default model.

    Later you can switch to:
    - GPT-4.1
    - Gemini
    - Claude
    - Llama
    without changing any project files.
    """

    return DEFAULT_MODEL
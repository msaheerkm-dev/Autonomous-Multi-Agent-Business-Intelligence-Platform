import os
from dotenv import load_dotenv

load_dotenv()

# =========================
# OLLAMA
# =========================

OLLAMA_URL = os.getenv("OLLAMA_URL")

MODEL_SMALL = os.getenv("MODEL_SMALL")
MODEL_LARGE = os.getenv("MODEL_LARGE")
MODEL_CRITIC = os.getenv("MODEL_CRITIC")


# =========================
# VECTOR DB
# =========================

CHROMA_PATH = os.getenv("CHROMA_PATH")


# =========================
# REDIS
# =========================

REDIS_URL = os.getenv("REDIS_URL")


# =========================
# LANGSMITH
# =========================

LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT")


# =========================
# SECURITY
# =========================

SECRET_KEY = os.getenv("SECRET_KEY")

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60)
)


# =========================
# RATE LIMITING
# =========================

REQUESTS_PER_MINUTE = int(
    os.getenv("REQUESTS_PER_MINUTE", 60)
)


# =========================
# SAFETY LIMITS
# =========================

MAX_WORKFLOW_TOKENS = int(
    os.getenv("MAX_WORKFLOW_TOKENS", 8000)
)

MAX_AGENT_ITERATIONS = int(
    os.getenv("MAX_AGENT_ITERATIONS", 5)
)


# =========================
# DATABASE
# =========================

POSTGRES_URL = os.getenv("POSTGRES_URL")
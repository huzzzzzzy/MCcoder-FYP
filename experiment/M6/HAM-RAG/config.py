import os
from pathlib import Path
import sys

from dotenv import load_dotenv

# Restrict visible GPUs globally unless CUDA_VISIBLE_DEVICES is already set.
if "CUDA_VISIBLE_DEVICES" not in os.environ:
    os.environ["CUDA_VISIBLE_DEVICES"] = "0,1,3,4"

PROJECT_ROOT = Path(__file__).resolve().parent
FYP_ROOT = PROJECT_ROOT.parents[2]
FYP_ENV_PATH = FYP_ROOT / ".env"
if str(FYP_ROOT) not in sys.path:
    sys.path.insert(0, str(FYP_ROOT))
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

DATA_DIR = PROJECT_ROOT / "benchmark"
EMBEDDING_MODEL_DIR = PROJECT_ROOT / "model" / "model_BGE-M3"
CLIP_MODEL_DIR = PROJECT_ROOT / "model" / "model_clip"
RERANKER_MODEL_DIR = PROJECT_ROOT / "model" / "model_bge-reranker-v2-m3"
LOG_DIR = PROJECT_ROOT / "logs"
PROMPT_DIR = PROJECT_ROOT / "prompt_bank"
DB_PATH = PROJECT_ROOT / "VectorDatabase"
LIB_DIR = PROJECT_ROOT / "lib"
RESULT_DIR = PROJECT_ROOT / "experiment_result"

load_dotenv(dotenv_path=FYP_ENV_PATH, override=False)

COMPAT_BASE_URL = os.getenv("COMPAT_BASE_URL", "").strip().rstrip("/")
COMPAT_API_KEY = os.getenv("COMPAT_API_KEY", "").strip()
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "").strip().rstrip("/") or "https://api.deepseek.com"
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "").strip()
DEEPSEEK_FLASH_MODEL = "deepseek-flash"
M6_VISION_MODEL = os.getenv("M6_VISION_MODEL", "").strip() or DEEPSEEK_FLASH_MODEL


def require_compat_credentials():
    if not COMPAT_BASE_URL or not COMPAT_API_KEY:
        raise ValueError(f"Set COMPAT_BASE_URL and COMPAT_API_KEY in {FYP_ENV_PATH}.")


def generation_connection(model_name: str) -> tuple[str, str]:
    if model_name == DEEPSEEK_FLASH_MODEL:
        if not DEEPSEEK_API_KEY:
            raise ValueError(f"Set DEEPSEEK_API_KEY in {FYP_ENV_PATH} to use {model_name}.")
        return DEEPSEEK_BASE_URL, DEEPSEEK_API_KEY
    require_compat_credentials()
    return COMPAT_BASE_URL, COMPAT_API_KEY


class MLLMConfig():
    MAX_TOKEN = 4000
    TEMPERATURE = 0.2
    TIMEOUT = 300


class SUMMARYConfig():
    SUMMARY_MODEL = M6_VISION_MODEL
    MAX_TOKEN = 3000
    TEMPERATURE = 0.2
    TIMEOUT = 60

    def __init__(self):
        self.SUMMARY_URL, self.SUMMARY_API = generation_connection(self.SUMMARY_MODEL)



class ModelManager:
    """
    Model manager class for quickly switching and retrieving model configurations
    """
    # Model name constants
    LLAMA_3_1_8B = "llama-3.1-8b"
    LLAMA_3_1_70B = "llama-3.1-70b"
    QWEN_2_5_7B = "qwen-2.5-7b"
    QWEN_2_5_72B = "qwen-2.5-72b"
    QWEN_2_5_VL_7B = "qwen-2.5-vl-7b"
    QWEN_2_5_VL_72B = "qwen-2.5-vl-72b"
    GPT_4o = "gpt-4o"
    GEMINI_2_5_FLASH = "gemini-2.5-flash"
    GEMINI_2_5_PRO = "gemini-2.5-pro"
    DEEPSEEK_V3 = "deepseek-v3"
    GPT_5 = "gpt-5"



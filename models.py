from llama_cpp import Llama
import os

# Absolute path to the model (safe on Windows)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf"
)

def load_model(n_ctx=2048, n_threads=4):
    """
    Loads the LLaMA model and returns an instance.
    """
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=n_ctx,
        n_threads=n_threads,
        n_batch=256,
        verbose=False
    )
    return llm

from llama_cpp import Llama
import os

MODEL_PATH = r"C:\Users\HP\CybersecX\models\Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf"

print(f"Loading model from: {MODEL_PATH}")
print(f"Model file exists: {os.path.exists(MODEL_PATH)}")

try:
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=512,
        n_threads=2,
        verbose=True
    )
    print("Model loaded successfully!")
    
    # Test with a simple prompt
    output = llm("Hello", max_tokens=10)
    print("Test output:", output)
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

from models import load_model

print("CybersecX AI loading...")
llm = load_model()

print("Model loaded successfully! Testing with a sample prompt...")

# Test with a sample prompt
test_prompt = "Hello, how are you?"
print(f"\nYou: {test_prompt}")

output = llm(
    test_prompt,
    max_tokens=100,
    stop=["</s>"]
)

print(f"\nAI: {output['choices'][0]['text'].strip()}\n")
print("Test completed successfully!")

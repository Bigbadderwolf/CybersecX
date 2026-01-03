from models import load_model

print("CybersecX AI loading...")
llm = load_model()

print("Ready! Type 'exit' to quit.\n")

while True:
    prompt = input("You: ")
    if prompt.lower() in ["exit", "quit"]:
        break

    output = llm(
        prompt,
        max_tokens=512,
        stop=["</s>"]
    )

    print("\nAI:", output["choices"][0]["text"].strip(), "\n")

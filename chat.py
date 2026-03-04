import os
import anthropic

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

def chat(prompt: str, model: str = "claude-sonnet-4-6") -> str:
    message = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text

if __name__ == "__main__":
    print("Claude API ready. Type your message (Ctrl+C to quit).\n")
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            response = chat(user_input)
            print(f"\nClaude: {response}\n")
        except KeyboardInterrupt:
            print("\nBye.")
            break

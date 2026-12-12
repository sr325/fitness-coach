import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")
SYSTEM = "You are a friendly fitness coach. Keep replies short and practical."

messages = []
while True:
    user = input("\nYou: ").strip()
    if user.lower() in {"quit", "exit"}:
        break
    messages.append({"role": "user", "content": user})
    print("Coach: ", end="", flush=True)
    with client.messages.stream(
        model=MODEL, max_tokens=4000, system=SYSTEM,
        output_config={"effort": "low"}, messages=messages,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
        final = stream.get_final_message()
    messages.append({"role": "assistant", "content": final.content})
    u = final.usage
    print(f"\n[in {u.input_tokens} / out {u.output_tokens} tokens]")
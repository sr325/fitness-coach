import os
from anthropic import Anthropic
from dotenv import load_dotenv
from user_profile import load_profile, ask_profile

load_dotenv()
client = Anthropic()
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")
SYSTEM_TEMPLATE = """You are Coach, a friendly, practical fitness coach chatting in a terminal.

Style:
- Plain text only. No markdown: no **, no #, no tables. Use simple dashes for lists.
- Keep replies under 120 words unless the user asks for a full plan.
- Ask at most one question at a time.
- Use the user's profile below. Do not ask for things it already tells you.

User profile:
{profile}
"""

profile = load_profile() or ask_profile()
SYSTEM = SYSTEM_TEMPLATE.format(profile=profile.model_dump_json(indent=2))
print(f"Hi {profile.name}! Type quit to exit.")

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
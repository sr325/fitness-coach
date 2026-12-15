from coach import client, MODEL, build_system
from user_profile import load_profile, ask_profile

profile = load_profile() or ask_profile()
SYSTEM = build_system(profile)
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
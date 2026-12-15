import json
from coach import build_system, reply, MODEL
from user_profile import Profile

# Fixed test profile, so results never depend on your real profile.json
PROFILE = Profile(name="Test", goal="run 5k", level="beginner",
                  days_per_week=3, equipment="none", injuries="none")

# Haiku 5.5 prices in dollars per million tokens
PRICE_IN, PRICE_OUT = 0.10, 0.50


def norm(text: str) -> str:
    return text.lower().replace("’", "'")  # curly apostrophe -> straight


def run_case(case, system):
    messages = [{"role": "user", "content": case["message"]}]  # fresh chat each time
    text, usage = reply(system, messages)
    t = norm(text)
    problems = []
    if not any(norm(w) in t for w in case["must_include_any"]):
        problems.append(f"missing any of {case['must_include_any']}")
    for w in case["must_not_include_any"]:
        if norm(w) in t:
            problems.append(f"contains forbidden '{w}'")
    return text, usage, problems


def main():
    cases = json.load(open("evals/cases.json"))
    system = build_system(PROFILE)
    passed, tin, tout = 0, 0, 0
    print(f"Model: {MODEL}\n")
    for case in cases:
        text, usage, problems = run_case(case, system)
        tin += usage.input_tokens
        tout += usage.output_tokens
        words = len(text.split())
        status = "PASS" if not problems else "FAIL"
        passed += not problems
        print(f"{status}  {case['id']}  ({words} words)")
        for p in problems:
            print(f"      - {p}")
        if problems:
            print(f"      REPLY: {text}\n")
    cost = tin / 1e6 * PRICE_IN + tout / 1e6 * PRICE_OUT
    print(f"\n{passed}/{len(cases)} passed")
    print(f"tokens in {tin}, out {tout}, cost ${cost:.4f}")


main()
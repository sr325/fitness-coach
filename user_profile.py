from pathlib import Path 
from pydantic import BaseModel

PROFILE_PATH = Path("profile.json")

class Profile(BaseModel):
    name: str
    goal: str
    level: str
    days_per_week: int 
    equipment: str 
    injuries: str = "none"

def load_profile() -> Profile | None: 
    if PROFILE_PATH.exists():
        return Profile.model_validate_json(PROFILE_PATH.read_text())
    return None 

def ask_number(prompt: str) -> int:
    """Keep asking until the user types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please type a number, like 3.")

def ask_profile() -> Profile: 
    print("Let's set your profile.")
    p = Profile(
        name=input("Name: ").strip(),
        goal=input("Main goal (e.g. run 5k, build muscle): ").strip(),
        level=input("Level (beginner/intermediate/advanced): ").strip(),
        days_per_week=ask_number("Days per week you can train: "),
        equipment=input("Equipment (none, dumbbells, full gym...): ").strip(),
        injuries=input("Injuries or health conditions (or none): ").strip() or "none",
    )
    PROFILE_PATH.write_text(p.model_dump_json(indent=2))
    return p
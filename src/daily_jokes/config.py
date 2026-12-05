from pathlib import Path
import os

PACKAGE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("DB_PATH", "data/jokes.db"))
SEED_PATH = PACKAGE_DIR / "seed_jokes.json"

MODEL = "claude-opus-5-5"
SYSTEM_PROMPT = (PACKAGE_DIR / "system_prompt.md").read_text(encoding="utf-8") 
USER_PROMPT = "Erfinde 1 neuen Witz basierend auf den Witzen, die bisher akzeptiert und abgelehnt wurden."

from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parents[2] / "prompts"


def load_prompt(filename: str) -> str:
    """
    Load a prompt template from app/prompts.
    """
    path = PROMPTS_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Prompt not found: {filename}")

    return path.read_text(encoding="utf-8")
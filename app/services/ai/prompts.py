from app.services.ai.utils import load_prompt


def executive_summary_prompt() -> str:
    return load_prompt("executive_summary.md")


def translation_prompt() -> str:
    return load_prompt("translation.md")
from pathlib import Path


def load_data(path: Path) -> list[str]:
    """Читает ингредиенты: один на каждой непустой строке."""
    text = path.read_text(encoding="utf-8")

    return [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]


def save_data(path: Path, ingredients: list[str]) -> None:
    """Сохраняет ингредиенты по одному на строку."""
    path.parent.mkdir(parents=True, exist_ok=True)

    text = "\n".join(ingredients)

    if ingredients:
        text += "\n"

    path.write_text(text, encoding="utf-8")
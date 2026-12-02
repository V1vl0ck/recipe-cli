import logging
from pathlib import Path


def configure_logging(path: Path) -> None:
    """Настраивает журнал с дозаписью в файл."""
    path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=path,
        filemode="a",
        encoding="utf-8",
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )


def write_log(message: str, level: int = logging.INFO) -> None:
    """Записывает сообщение с указанным уровнем."""
    logger = logging.getLogger("recipecli")
    logger.log(level, message)
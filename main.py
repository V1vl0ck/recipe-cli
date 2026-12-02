import argparse
import logging
import sys
from collections.abc import Callable
from pathlib import Path

from recipecli import __version__
from recipecli.analyzers import Recipe
from recipecli.app_logging import configure_logging, write_log
from recipecli.factories import (
    create_heater,
    create_marinator,
    create_slicer,
)
from recipecli.file_io import load_data, save_data
from recipecli.pipeline import CookingPipeline


def report_error(message: str, exit_code: int) -> int:
    """Показывает ошибку, записывает её и возвращает код завершения."""
    print(f"Ошибка: {message}", file=sys.stderr)

    write_log(message, logging.ERROR)
    write_log(f"Завершение с кодом {exit_code}")

    return exit_code

def build_operations(
    args: argparse.Namespace,
) -> list[Callable[[str], str]]:
    """Создаёт операции по указанным аргументам."""
    operations: list[Callable[[str], str]] = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))

    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))

    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    return operations

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Нарезка, маринование и нагрев ингредиентов.",
        epilog=(
            "Пример: python main.py -i data/input.txt "
            "--thickness 0.5 --sauce BBQ --temperature 180"
        ),
    )

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Входной текстовый файл: один ингредиент на строку.",
    )

    parser.add_argument(
        "--output", "-o",
        default="data/output.txt",
        help="Выходной файл (по умолчанию: data/output.txt).",
    )

    parser.add_argument(
        "--mode", "-m",
        choices=["process", "analyze"],
        default="process",
        help="Режим работы (по умолчанию: process).",
    )

    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Показывать подробности обработки.",
    )

    parser.add_argument(
        "--thickness",
        type=float,
        default=None,
        help="Толщина нарезки в миллиметрах.",
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default=None,
        help="Соус для маринования.",
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=None,
        help="Температура нагрева в градусах Цельсия.",
    )

    return parser.parse_args()

def mode_process(
    data: list[str],
    args: argparse.Namespace,
) -> list[str]:
    """Обрабатывает ингредиенты через конвейер."""
    operations = build_operations(args)

    if not operations:
        print("Предупреждение: операции не заданы — данные без изменений.")
        return data

    pipeline = CookingPipeline(operations)
    return pipeline.process(data, verbose=args.verbose)

def mode_analyze(
    data: list[str],
    args: argparse.Namespace,
) -> Recipe:
    """Обрабатывает рецепт и показывает размер и историю операций."""
    operations = build_operations(args)
    recipe = Recipe(data)

    if not operations:
        print("Предупреждение: операции не заданы — данные без изменений.")

    for operation in operations:
        recipe(operation)
    
        write_log(
            f"Применена операция: {operation.__name__}; "
            f"количество ингредиентов после операции: {len(recipe)}"
        )

        if args.verbose:
            print(f"Применена операция: {operation.__name__}")
            print(recipe)

    print(f"Количество ингредиентов: {len(recipe)}")
    print(f"История операций: {recipe.history()}")

    return recipe

def main() -> int:
    """Запускает выбранный режим и ведёт журнал работы."""
    args = parse_args()

    try:
        configure_logging(Path("data/app.log"))
    except OSError as error:
        print(
            f"Ошибка: не удалось открыть журнал: {error}",
            file=sys.stderr,
        )
        return 2

    write_log(f"Запуск recipecli, версия {__version__}")
    write_log(f"Аргументы: {vars(args)}")

    input_path = Path(args.input)

    try:
        data = load_data(input_path)
    except FileNotFoundError:
        return report_error(
            f"Входной файл не найден: {input_path}",
            1,
        )
    except IsADirectoryError:
        return report_error(
            f"Вместо файла указана папка: {input_path}",
            1,
        )
    except PermissionError:
        return report_error(
            f"Нет прав на чтение файла: {input_path}",
            1,
        )
    except UnicodeDecodeError:
        return report_error(
            f"Файл должен содержать текст в UTF-8: {input_path}",
            3,
        )
    except OSError as error:
        return report_error(
            f"Ошибка чтения файла {input_path}: {error}",
            1,
        )

    write_log(
        f"Загружен файл {input_path}; "
        f"количество ингредиентов: {len(data)}"
    )

    if not data:
        message = "Входной файл не содержит ингредиентов."
        print(f"Предупреждение: {message}")
        write_log(message, logging.WARNING)

    write_log(f"Выбран режим: {args.mode}")

    if args.mode == "process":
        result = mode_process(data, args)
        output_path = Path(args.output)

        try:
            save_data(output_path, result)
        except PermissionError:
            return report_error(
                f"Нет прав на запись: {output_path}",
                2,
            )
        except OSError as error:
            return report_error(
                f"Ошибка сохранения в {output_path}: {error}",
                2,
            )

        write_log(
            f"Результат сохранён: {output_path}; "
            f"количество ингредиентов: {len(result)}"
        )
        print(f"Результат сохранён: {output_path}")

    elif args.mode == "analyze":
        recipe = mode_analyze(data, args)

        write_log(
            f"Анализ завершён; ингредиентов: {len(recipe)}; "
            f"история: {recipe.history()}"
        )

    write_log("Завершение с кодом 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())

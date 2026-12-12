# Отчёт о покрытии кода

## Запуск

```bash
python -m coverage run --source=src/recipecli -m pytest tests/ -v
python -m coverage report -m
python -m coverage html
```

## Результат

Общее покрытие — 74%: выполнено 96 из 129 исполняемых строк.
Требование покрытия не менее 70% выполнено.

Основные модули:
- factories/fabric.py — 100%;
- decorators/decorators.py — 100%;
- analyzers/recipe.py — 100%;
- pipeline/cooking_pipeline.py — 100%.

## Report
| Модуль | Stmts | Miss | Cover | Missing |
|---|---:|---:|---:|---|
| `src/recipecli/__init__.py` | 4 | 0 | 100% | — |
| `src/recipecli/analyzers/__init__.py` | 2 | 0 | 100% | — |
| `src/recipecli/analyzers/recipe.py` | 14 | 0 | 100% | — |
| `src/recipecli/decorators/__init__.py` | 2 | 0 | 100% | — |
| `src/recipecli/decorators/decorators.py` | 35 | 0 | 100% | — |
| `src/recipecli/factories/__init__.py` | 2 | 0 | 100% | — |
| `src/recipecli/factories/fabric.py` | 19 | 0 | 100% | — |
| `src/recipecli/file_io.py` | 10 | 10 | 0% | 1–24 |
| `src/recipecli/logger.py` | 23 | 23 | 0% | 1–50 |
| `src/recipecli/pipeline/__init__.py` | 2 | 0 | 100% | — |
| `src/recipecli/pipeline/cooking_pipeline.py` | 16 | 0 | 100% | — |
| **TOTAL** | **129** | **33** | **74%** | — |

## Анализ непокрытого кода

Модули `file_io.py` и `logger.py` имеют покрытие **0%**, поскольку текущие тесты не вызывают функции чтения и записи файлов и настройку логирования.

Проверка `log_calls` использует фикстуру `caplog`, поэтому не выполняет `setup_logging()`.

Для повышения покрытия можно добавить:

- тесты чтения и записи файлов с использованием `tmp_path`;
- тесты настройки уровней и обработчиков логирования.
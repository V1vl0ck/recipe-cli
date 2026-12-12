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

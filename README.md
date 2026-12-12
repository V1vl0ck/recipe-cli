# recipe-cli

Консольная утилита для обработки ингредиентов. Поддерживает нарезку, маринование,
нагрев и просмотр истории преобразований рецепта.

Лабораторная работа № 10, **вариант 13**, задание ЛР № 8 — **Closure_3**,
предметная область — «Ингредиенты / рецепты».

## Входные данные

Конвейер принимает список названий ингредиентов (`list[str]`). Выбран формат
`.txt`, поскольку каждый ингредиент задаётся одним названием на отдельной строке.
Файл читается в кодировке UTF-8. Пустые строки пропускаются, пробелы по краям
названий удаляются.

Пример `data/input.txt`

```text
tomato
chicken
potato
```

Операции применяются в фиксированном порядке — нарезка, маринование, нагрев.
Порядок аргументов в командной строке на это не влияет. Например, нарезка
толщиной 2.5 мм и маринование в BBQ дают `tomato_sliced_2.5mm_in_BBQ`.

## Структура проекта

```text
recipe-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── REPORT_DEBUGGING.md
├── REPORT_PROFILING.md
├── profiling /
├   ├──benchmark.py
├── data/
│   ├── input.txt
│   ├── empty.txt
│   ├── output.txt                 # создаётся при обработке
│   └── app.log                    # журнал запусков
├── examples/
├── src/
│   └── recipecli/
│       ├── __init__.py
│       ├── logger.py
│       ├── file_io.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── fabric.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── decorators.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── recipe.py
│       └── pipeline/
│           ├── __init__.py
│           └── cooking_pipeline.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

Четыре части ЛР № 8 размещены в подпакетах `factories`, `decorators`, `analyzers`
и `pipeline`. Фабрики создают замыкания с настройками операций. `CookingPipeline`
обрабатывает ингредиенты, `Recipe` хранит ингредиенты и историю операций.
Декораторы предоставляют логирование вызовов, счётчик вызовов и повторные попытки.

## Установка

Требуется Python 3.10 или новее. Внешних зависимостей нет.

На macOS и Linux выполни из корня проекта:

```sh
python3 -m venv .venv
source .venv/bin/activate
export PYTHONPATH="$PWD/src"
```

В новом терминале снова активируй `.venv` и выполни `export` из корня проекта.

## Примеры запуска

Команды ниже выполняются в активированном окружении.

Справка по аргументам

```sh
python main.py --help
```

Нарезка с сохранением в `data/output.txt`

```sh
python main.py -i data/input.txt --thickness 2.5
```

Все три операции, отдельный выходной файл и подробный вывод шагов

```sh
python main.py -i data/input.txt -o data/cooked.txt -m process --thickness 2.5 --sauce BBQ --temperature 180 -v
```

Содержимое `data/cooked.txt` после этого запуска

```text
tomato_sliced_2.5mm_in_BBQ_heated_180C
chicken_sliced_2.5mm_in_BBQ_heated_180C
potato_sliced_2.5mm_in_BBQ_heated_180C
```

Анализ рецепта с маринованием и нагревом

```sh
python main.py -i data/input.txt -m analyze --sauce BBQ --temperature 180
```

Вывод для приведённого входного файла

```text
Количество ингредиентов: 3
История операций: ['marinate', 'heat']
```

Подробный анализ с просмотром ингредиентов после операции

```sh
python main.py -i data/input.txt -m analyze --thickness 1 -v
```

Сохранение исходного списка ингредиентов без преобразований

```sh
python main.py -i data/input.txt
```

При отсутствии операций программа выводит предупреждение и продолжает работу.

## Аргументы CLI

| Аргумент | Короткий | Тип | Значение по умолчанию | Назначение |
| --- | --- | --- | --- | --- |
| `--input` | `-i` | `str` | Обязательный | Путь к входному файлу UTF-8 |
| `--output` | `-o` | `str` | `data/output.txt` | Путь к результату в режиме `process` |
| `--mode` | `-m` | `str` | `process` | Режим `process` или `analyze` |
| `--verbose` | `-v` | Флаг | `False` | Подробный вывод шагов в терминал |
| `--thickness` | — | `float` | `None` | Толщина нарезки в миллиметрах |
| `--sauce` | — | `str` | `None` | Название соуса |
| `--temperature` | — | `int` | `None` | Температура нагрева в °C |
| `--help` | `-h` | Флаг | — | Справка и завершение |

Каждый указанный параметр преобразования добавляет соответствующую операцию из
`create_slicer`, `create_marinator` или `create_heater`. Числовые параметры
проверяются `argparse` на соответствие типу. Проверка допустимых диапазонов
толщины и температуры в текущей реализации отсутствует.

Режим `process` использует `CookingPipeline` и сохраняет результат по одному
ингредиенту на строку. Родительские каталоги выходного файла создаются автоматически.
Повторная запись по тому же пути заменяет содержимое файла.

Режим `analyze` применяет операции через `Recipe`, выводит количество ингредиентов
и историю. Флаг `-v` дополнительно показывает первые три ингредиента после каждого
шага. Результат этого режима выводится в терминал, аргумент `--output` используется
только режимом `process`.

## Ошибки и коды завершения

| Ситуация | Поведение | Код |
| --- | --- | --- |
| Успешная обработка или анализ | Результат и запись в журнале | `0` |
| Пустой входной файл | Предупреждение, продолжение с пустым списком | `0` |
| Входной файл отсутствует | Сообщение с путём | `1` |
| Входной путь указывает на папку | Сообщение об ошибке | `1` |
| Нет прав на чтение | Сообщение об ошибке | `1` |
| Ошибка записи результата или открытия журнала | Сообщение об ошибке | `2` |
| Пропущен обязательный аргумент, неверный тип или режим | Сообщение `argparse` | `2` |
| Входной файл содержит некорректный UTF-8 | Сообщение о кодировке | `3` |

Примеры проверки в macOS / Linux. Выполняйте каждую пару команд последовательно,
чтобы `echo $?` показала код именно предыдущего запуска.

```sh
python main.py -i missing.txt
echo $?

python main.py -i data/
echo $?

touch data/empty.txt
python main.py -i data/empty.txt
echo $?
```

Ожидаемые коды — `1`, `1`, `0`. В PowerShell код завершения показывает
`$LASTEXITCODE`. Для выбранного построчного текстового формата любая непустая
строка считается названием ингредиента.

## Логирование

Логирование настраивается функцией `setup_logging()` в модуле
`src/recipecli/logger.py`.

Сообщения одновременно выводятся в консоль и записываются
в `data/app.log`. Файл открывается в режиме дозаписи с кодировкой UTF-8.

Используются следующие уровни:

| Уровень | Назначение |
|---|---|
| DEBUG | Вызовы функций и промежуточные результаты обработки |
| INFO | Основные события и результаты работы |
| WARNING | Пустой входной файл, отсутствие операций, повторные попытки |
| ERROR | Ошибки чтения и записи файлов |

Без `--verbose` консоль показывает INFO, WARNING и ERROR.
С `--verbose` дополнительно отображается DEBUG.
В файл записываются сообщения всех перечисленных уровней.

Пример обычного запуска:

```bash
python main.py -i data/input.txt --thickness 2.5
```

Запуск с подробным выводом:

```bash
python main.py -i data/input.txt --thickness 2.5 --sauce BBQ --temperature 180 --verbose
```

Формат записей:

```text
[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение
```

## Отладка

Исправленный скрипт варианта Closure_3 находится в
`debugging/баг_для_closure_3.py`.

Для запуска отладки:

1. Открыть скрипт в IDE.
2. Установить точку останова слева от номера строки.
3. Запустить отладчик: F5 в VS Code или Shift+F9 в PyCharm.
4. Выполнять код пошагово через Step Over и Step Into.
5. Проверять значения переменных и сравнивать их с ожидаемыми.

При необходимости выбрать в IDE интерпретатор из `.venv`.

Найденные ошибки, способы их обнаружения и исправления описаны
в [отчёте об отладке](REPORT_DEBUGGING.md).

## Профилирование

Профилирование выполняется из корня проекта в активированном
виртуальном окружении.

Подготовка для macOS и Linux:

```bash
source .venv/bin/activate
export PYTHONPATH="$PWD/src"
```

### cProfile

Измерение полного запуска режима `process`:

```bash
python -m cProfile -o profiling/process.prof main.py -i data/input.txt -m process --thickness 2.5 --sauce BBQ --temperature 180
```

Измерение полного запуска режима `analyze`:

```bash
python -m cProfile -o profiling/analyze.prof main.py -i data/input.txt -m analyze --thickness 2.5 --sauce BBQ --temperature 180
```

Сохранение топ-20 записей по накопленному времени в текстовые файлы:

```bash
python -c 'import pstats; pstats.Stats("profiling/process.prof").strip_dirs().sort_stats("cumulative").print_stats(20)' > profiling/process.txt
```

```bash
python -c 'import pstats; pstats.Stats("profiling/analyze.prof").strip_dirs().sort_stats("cumulative").print_stats(20)' > profiling/analyze.txt
```

### timeit

Скрипт `profiling/benchmark.py` измеряет нарезку, маринование,
нагрев, применение функции-конвейера, `CookingPipeline.process`
и обработку через `Recipe`.

Каждый вариант выполняется 1000 раз на трёх ингредиентах.
Результаты выводятся через логгер проекта.

Запуск с сохранением консольных сообщений:

```bash
python profiling/benchmark.py 2> profiling/timeit.txt
```

Результаты также записываются в `data/app.log`.
Время `CookingPipeline.process` включает DEBUG-логирование в файл.

Итоговые результаты, сравнение режимов и рекомендации приведены
в [отчёте о профилировании](REPORT_PROFILING.md).

Файлы `*.prof`, `*.out`, `profiling/*.txt` и `data/app.log`
исключены из Git. Скрипт измерений и отчёты включены в репозиторий.

## Тесты

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

Запуск всех тестов из корня проекта:

```bash
python -m pytest tests/ -v
```

## Покрытие кода

```bash
python -m coverage run --source=src/recipecli -m pytest tests/ -v
python -m coverage report -m
python -m coverage html
```

Покрытие пакета recipecli — 74%.
Подробный анализ приведён в REPORT_COVERAGE.md.
HTML-отчёт создаётся в htmlcov/index.html.

## Author
Чудинов Даниил ИКНТ ИТ-2

Ссылка на репозиторий - https://github.com/V1vl0ck/recipe-cli

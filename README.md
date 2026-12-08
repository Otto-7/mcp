MCP-сервер для автоматизированной обработки результатов статического анализа программного обеспечения.

## О проекте
Цель - разработать программный прототип MCP-сервера для загрузки, нормализации и аналитической обработки результатов SAST с последующим предоставлением этих данных большой языковой модели.

## Текущий этап
8 — Подготовка опытного образца.

Подробнее — в [План работы](docs/plan.md)

## Быстрый старт
```bash
# Клонирование репозитория
git clone -b develop https://github.com/Otto-7/mcp.git
cd MCP-security-server

# Создание окружения в папке с кодом
python -m venv .venv

# Активация для Windows:
.venv\Scripts\activate
# Для Linux/macOS:
source .venv/bin/activate

# Установка зависимостей
pip install fastmcp
```
## Подключение к LLM в Windows
```bash
# Регистрация сервера и добавление файла
codex mcp add security-audit -- <ПУТЬ_К_ПРОЕКТУ>\.venv\Scripts\python.exe <ПУТЬ_К_ПРОЕКТУ>\src\mcp_sarif_analyzer\server.py --sarif <ПУТЬ_К_ПРОЕКТУ>\data\input\ВАШ_ФАЙЛ.sarif
# Запуск
codex
# Проверить, что нейросеть видит сервер
/mcp
# Вставить промт
```

## Подключение к LLM в Linux
```bash
# Путь
pwd [home/user/mcp]
# Регистрация сервера
codex mcp add security-audit -- <ПУТЬ_К_ПРОЕКТУ>/.venv/bin/python <ПУТЬ_К_ПРОЕКТУ>/src/mcp_sarif_analyzer/server.py --sarif <ПУТЬ_К_ПРОЕКТУ>/data/input/ВАШ_ФАЙЛ.sarif
# Запуск
codex
# Проверить, что нейросеть видит сервер
/mcp
# Вставить промт
```

## Документация

- [План работы](docs/plan.md) 
- [Архитектура](docs/architecture.md) 
- [Теоретическая сводка](docs/research/)

## Зависимости
В проекте используется только одна внешняя библиотека:
* **`fastmcp`** — фреймворк для создания MCP-сервера.

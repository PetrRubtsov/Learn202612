"""Конфигурация проекта: пути, параметры модели, версия промпта.

Все значения читаются из переменных окружения (файл .env),
чтобы эксперимент был воспроизводимым: параметры не «зашиты» в код,
а фиксируются в одном месте и логируются при каждом запуске.
"""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# Загружаем .env из корня проекта (если файла нет — просто пропускаем)
load_dotenv()

# --- Корень проекта и пути ---
PROJECT_ROOT = Path(__file__).resolve().parent

KNOWLEDGE_BASE_DIR = PROJECT_ROOT / os.getenv("KNOWLEDGE_BASE_DIR", "data/knowledge_base")
GOLDEN_SET_PATH = PROJECT_ROOT / os.getenv("GOLDEN_SET_PATH", "data/golden_set.xlsx")
INDEX_PATH = PROJECT_ROOT / os.getenv("INDEX_PATH", "index.pkl")
PROMPTS_DIR = PROJECT_ROOT / "prompts"

# --- GigaChat ---
ACCESS_TOKEN = os.getenv("GIGACHAT_ACCESS_TOKEN", "")
MODEL = os.getenv("GIGACHAT_MODEL", "GigaChat")
EMBEDDINGS_MODEL = os.getenv("GIGACHAT_EMBEDDINGS_MODEL", "Embeddings")

# --- Параметры генерации (фиксируем для воспроизводимости) ---
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.1"))
TOP_P = float(os.getenv("TOP_P", "0.9"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))

# --- Версия промпта ---
PROMPT_VERSION = os.getenv("PROMPT_VERSION", "v1_baseline")

# --- Параметры RAG (можно менять в экспериментах) ---
CHUNK_MAX_CHARS = 1200      # максимальная длина чанка в символах
TOP_K = 5                   # сколько чанков подставляем в промпт

# --- Валидация при старте ---
def validate() -> None:
    """Проверяет, что критичные настройки заданы. Вызывается при запуске."""
    if not ACCESS_TOKEN:
        raise RuntimeError(
            "GIGACHAT_ACCESS_TOKEN не задан. Скопируйте .env.example в .env "
            "и вставьте токен GigaChat."
        )


if __name__ == "__main__":
    print(f"MODEL={MODEL}")
    print(f"EMBEDDINGS_MODEL={EMBEDDINGS_MODEL}")
    print(f"TEMPERATURE={TEMPERATURE}, TOP_P={TOP_P}, MAX_TOKENS={MAX_TOKENS}")
    print(f"PROMPT_VERSION={PROMPT_VERSION}")
    print(f"KNOWLEDGE_BASE_DIR={KNOWLEDGE_BASE_DIR}")
    print(f"GOLDEN_SET_PATH={GOLDEN_SET_PATH}")

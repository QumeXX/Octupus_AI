import json
from openai import OpenAI
from functools import lru_cache
import hashlib
from cache import ai_cache  # Импортируем наш кэш


# Кэшируем модели чтобы не создавать словарь каждый раз
@lru_cache(maxsize=1)
def get_models():
    return {
        "DeepSeek: DeepSeek V3.1 (free)": "deepseek/deepseek-chat-v3.1:free",
        "OpenAI: gpt-oss-120b (free)": "openai/gpt-oss-120b:free",
        "Google: Gemma 3n 2B (free)": "google/gemma-3n-e2b-it:free",
        "OpenAI: gpt-oss-20b (free)": "openai/gpt-oss-20b:free",
        "TNG: DeepSeek R1T2 Chimera (free)": "tngtech/deepseek-r1t2-chimera:free"
    }


# Глобальный клиент для повторного использования
_client = None


def get_client(api_key):
    """Получаем или создаем клиента с кэшированием"""
    global _client
    if _client is None:
        _client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            timeout=30.0  # Таймаут для избежания зависаний
        )
    return _client


def AI_func(msg, api_k, model_):
  try:
    # Создаем ключ для кэширования
    cache_key = hashlib.md5(f"{msg}_{model_}".encode()).hexdigest()

    # Проверяем кэш
    cached_response = ai_cache.get(cache_key)
    if cached_response:
      return cached_response

      # Основная логика...
    models = get_models()
    model_id = models.get(model_)

    if not model_id:
      return f"❌ Модель '{model_}' не найдена"

    client = get_client(api_k)

    completion = client.chat.completions.create(
      model=model_id,
      messages=[{"role": "user", "content": msg}],
      max_tokens=1500,
      temperature=0.7,
      stream=False
    )

    result = completion.choices[0].message.content

    # Сохраняем в кэш
    ai_cache.set(cache_key, result)

    return result

  except Exception as e:
      # Более информативные ошибки
      error_msg = f"❌ Ошибка AI: {str(e)[:100]}..."
      if "401" in str(e):
          error_msg = "🔑 Неверный API ключ или закончился лимит"
      elif "429" in str(e):
          error_msg = "⏳ Слишком много запросов. Попробуйте позже"
          print(e)
      elif "timeout" in str(e).lower():
          error_msg = "⏰ Таймаут запроса. Попробуйте снова"

      return error_msg
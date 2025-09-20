import pytesseract
from PIL import Image
import os
from functools import lru_cache


# Кэшируем путь к Tesseract
@lru_cache(maxsize=1)
def get_tesseract_path():
    """Получаем путь к Tesseract с проверкой"""
    paths_to_try = [
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        r'C:\Tesseract-OCR\tesseract.exe',
        '/usr/bin/tesseract',  # Для Linux
        '/usr/local/bin/tesseract'  # Для Mac
    ]

    for path in paths_to_try:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            return path

    return None


# Предзагружаем ошибку чтобы не создавать каждый раз
TESSERACT_ERROR_HTML = """
<div style='color: #ff6b6b;'>
    <h3>❌ Tesseract не установлен</h3>
    <p>Для работы с изображениями требуется Tesseract OCR</p>
    <a href='https://github.com/tesseract-ocr/tesseract/releases/download/5.5.0/tesseract-ocr-w64-setup-5.5.0.20241111.exe' 
       style='color: #4ecdc4; text-decoration: underline;'>
       📥 Скачать Tesseract
    </a>
    <p style='color: #ffe66d; font-size: 12px; margin-top: 8px;'>
        *При установке выберите Russian и Maths языки*
    </p>
</div>
"""


def text_response():
    """Оптимизированное распознавание текста"""
    try:
        # Быстрая проверка существования файла
        if not os.path.exists('img.png'):
            return True, "📷 Изображение не найдено. Сделайте скриншот сначала."

        # Получаем путь к Tesseract
        tesseract_path = get_tesseract_path()
        if not tesseract_path:
            return True, TESSERACT_ERROR_HTML

        # Быстрая загрузка и обработка изображения
        with Image.open('img.png') as img:
            # Оптимизация изображения для лучшего распознавания
            if img.mode != 'RGB':
                img = img.convert('RGB')

            # Увеличиваем контраст для лучшего распознавания
            img = img.point(lambda x: 0 if x < 128 else 255)

            # Распознавание с оптимизированными параметрами
            txt = pytesseract.image_to_string(
                img,
                lang='rus+eng',  # rus+equ может быть медленнее
                config='--psm 6 --oem 3'  # Оптимальные параметры
            )

        # Быстрая очистка текста
        txt = txt.strip()
        if not txt:
            return True, "🔍 Не удалось распознать текст на изображении"

        return False, txt

    except Exception as e:
        # Логируем ошибку но не показываем пользователю детали
        print(f"OCR Error: {e}")
        return True, TESSERACT_ERROR_HTML
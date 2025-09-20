import sys
import json
import os

from PySide6 import QtWidgets, QtCore, QtGui
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit
from PySide6.QtCore import QThread, Signal, QTimer, Qt
from PySide6.QtGui import QDesktopServices

from PIL import ImageGrab

from GUI.uiMain import Ui_MainWindow
from GUI.uiSettings import Ui_SettingsMenu

from Logic import text_response
from custom_commands import check_custom_command
from AI import AI_func


class AnimatedTextBrowser:
    def __init__(self, text_browser):
        self.text_browser = text_browser
        self._display_text = ""
        self._current_text = ""
        self._current_index = 0
        self._typing_speed = 30  # ms per character
        self._timer = QTimer()
        self._timer.setTimerType(QtCore.Qt.PreciseTimer)
        self._timer.timeout.connect(self._type_next_character)

        self._html_tags = {'<a href', '<b>', '<i>', '<u>', '<br>', '<p>', '<h1>', '<h2>', '<h3>', '<div>'}

        # Включаем поддержку HTML ссылок
        self.text_browser.setOpenExternalLinks(True)
        self.text_browser.setOpenLinks(False)
        self.text_browser.anchorClicked.connect(self._handle_link_click)

        # Настройка стиля QTextBrowser
        self.text_browser.setStyleSheet("""
            QTextBrowser {
                background-color:rgb(60, 60, 60);
                font-weight: bold;
                font: 63 15pt "Inter 24pt SemiBold";
                border: 1px;
                border-top-left-radius: 15px;
                border-top-right-radius: 15px;
                border-bottom-left-radius: 0px;
                border-bottom-right-radius: 0px;
                padding: 12px;
                color: #FFF;
            }
        """)

    def _handle_link_click(self, url):
        """Обрабатывает клик по ссылке - открывает в браузере"""
        QDesktopServices.openUrl(url)

    def set_animated_text(self, text, speed=30):
        """Установить текст с анимацией печати"""
        self._timer.stop()
        self._display_text = text
        self._current_text = ""
        self._current_index = 0
        self._typing_speed = speed
        self._is_html = any(tag in text for tag in self._html_tags)
        self.text_browser.clear()
        self._timer.start(self._typing_speed)

    def _type_next_character(self):
        """Оптимизированная печать символов"""
        if self._current_index >= len(self._display_text):
            self._timer.stop()
            return

        # Добавляем сразу по 2-3 символа для ускорения
        chunk_size = 3 if self._typing_speed > 20 else 1
        end_index = min(self._current_index + chunk_size, len(self._display_text))

        self._current_text += self._display_text[self._current_index:end_index]
        self._current_index = end_index

        if self._is_html:
            self.text_browser.setHtml(self._current_text)
        else:
            self.text_browser.setPlainText(self._current_text)

        # Прокрутка вниз
        self.text_browser.verticalScrollBar().setValue(
            self.text_browser.verticalScrollBar().maximum()
        )

    def instant_text(self, text):
        """Мгновенная установка текста без анимации"""
        self._timer.stop()
        self._display_text = text
        self._current_text = text
        if any(tag in text for tag in self._html_tags):
            self.text_browser.setHtml(text)
        else:
            self.text_browser.setPlainText(text)

    def clear_animated(self):
        """Очистка с анимацией"""
        self._timer.stop()
        self._display_text = ""
        self._current_text = ""
        self.text_browser.clear()


class SnippingWidget(QtWidgets.QMainWindow):
    closed = Signal()

    def __init__(self, parent=None):
        super(SnippingWidget, self).__init__(parent)
        self.setAttribute(QtCore.Qt.WA_NoSystemBackground, True)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground, True)
        self.setStyleSheet("background:transparent;")
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)

        self.outsideSquareColor = "blue"
        self.squareThickness = 2

        self.start_point = QtCore.QPoint()
        self.end_point = QtCore.QPoint()

    def mousePressEvent(self, event):
        self.start_point = event.pos()
        self.end_point = event.pos()
        self.update()

    def mouseMoveEvent(self, event):
        self.end_point = event.pos()
        self.update()

    def mouseReleaseEvent(self, event):
        r = QtCore.QRect(self.start_point, self.end_point).normalized()
        self.hide()
        img = ImageGrab.grab(bbox=r.getCoords())
        img.save("img.png")
        QtWidgets.QApplication.restoreOverrideCursor()
        self.closed.emit()
        self.start_point = QtCore.QPoint()
        self.end_point = QtCore.QPoint()

    def paintEvent(self, event):
        trans = QtGui.QColor(22, 100, 233)
        r = QtCore.QRectF(self.start_point, self.end_point).normalized()
        qp = QtGui.QPainter(self)
        trans.setAlphaF(0.2)
        qp.setBrush(trans)
        outer = QtGui.QPainterPath()
        outer.addRect(QtCore.QRectF(self.rect()))
        inner = QtGui.QPainterPath()
        inner.addRect(r)
        r_path = outer - inner
        qp.drawPath(r_path)
        qp.setPen(
            QtGui.QPen(QtGui.QColor(self.outsideSquareColor), self.squareThickness)
        )
        trans.setAlphaF(0)
        qp.setBrush(trans)
        qp.drawRect(r)


class Settings(QtWidgets.QMainWindow):
    show_settings = Signal()

    def __init__(self, parent=None):
        super(Settings, self).__init__(parent)
        self.ui_window = Ui_SettingsMenu()
        self.ui_window.setupUi(self)

        self.api = self.ui_window.API_KEY
        self.combo = self.ui_window.AIBox
        self.combo.setCurrentIndex(4)
        self.app_settings = AppSettings()
        self.load_settings()

    def open_settings(self):
        self.show()
        self.load_settings()

    def closeEvent(self, event):
        self.save_settings()
        event.accept()

    def save_settings(self):
        self.app_settings.save_text_data(self.api.text(), self.combo.currentText())

    def load_settings(self):
        text_data, ai_data = self.app_settings.load_text_data()
        self.api.setText(text_data)
        index = self.combo.findText(ai_data, QtCore.Qt.MatchFixedString)
        if index >= 0:
            self.combo.setCurrentIndex(index)


class OlympChampion(QMainWindow):
    def __init__(self):
        super(OlympChampion, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Предварительная инициализация
        self._preload_resources()

        # Оптимизированные соединения
        self._setup_connections()

        # Быстрая загрузка настроек
        self.app_settings = AppSettings()
        self.settings_data = self.app_settings.load_text_data()

        # Отложенная инициализация тяжелых компонентов
        QtCore.QTimer.singleShot(100, self._delayed_init)

    def _preload_resources(self):
        """Предзагрузка ресурсов"""
        self.style_octopus = "style='color: rgba(126, 129, 255, 0.8); margin-bottom: 10px;'"
        self.animated_answer = AnimatedTextBrowser(self.ui.answer)

    def _setup_connections(self):
        """Оптимизированные подключения сигналов"""
        self.ui.SettingsButton.clicked.connect(self.show_settings)
        self.ui.ScreenButton.clicked.connect(self.activateSnipping)
        self.ui.FindButton.clicked.connect(self.find_result_by_text)
        self.question = self.ui.Question
        self.question.returnPressed.connect(self.find_result_by_text)

    def _delayed_init(self):
        """Отложенная инициализация тяжелых компонентов"""
        self.ui_settings = Settings(self)
        self.snipper = SnippingWidget()
        self.snipper.closed.connect(self.on_closed)

        # Быстрое приветственное сообщение
        self.animated_answer.set_animated_text(
            f"""<div><p>Привет! Меня зовут <h1 {self.style_octopus}>🪼 AI Octopus</h1> Готов помочь!</p></div>""",
            20  # Увеличили скорость
        )

    def show_settings(self):
        self.ui_settings.open_settings()

    def activateSnipping(self):
        self.snipper.showFullScreen()
        QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CrossCursor)
        self.hide()

    def on_closed(self):
        self.animated_answer.set_animated_text(
            f"""<div><h1 {self.style_octopus}>🪼 Анализирую ваш запрос...</h1></div>""", 10)
        self.show()
        self.adjustSize()
        self.AI_module()

    def AI_module(self):
        """Оптимизированный запуск AI"""
        api_k, model_k = self.settings_data

        # Быстрый показ статуса
        self.animated_answer.instant_text(f"""<div><h1 {self.style_octopus}>🪼 Обработка...</h1></div>""")

        self.ai_thread = Ai(self.question.text(), api_k, model_k)
        self.ai_thread.result_ready.connect(self.update_result)
        self.ai_thread.start()

    def update_result(self, result):
        """Быстрое обновление результата"""
        html_content = f"""
        <div>
            <h1 {self.style_octopus}>🪼 AI Octopus</h1>
            <div>{result}</div>
        </div>
        """
        self.animated_answer.set_animated_text(html_content, 10)

    def find_result_by_text(self):
        text = self.question.text().strip()
        if text:
            self.animated_answer.instant_text(
                f"""<div><h2>👤 Ваш запрос: {text}</h2><h2 {self.style_octopus}>🪼 Анализирую ваш запрос...</h2></div>""")
            self.AI_module()
            self.question.clear()


class AppSettings:
    def __init__(self):
        self.settings_file = "settings.json"
        self._cache = None
        self._last_modified = 0

    def save_text_data(self, text, text2):
        """Быстрое сохранение с кэшированием"""
        settings_data = {
            "textData": text,
            "aiData": text2
        }
        self._save_settings(settings_data)
        self._cache = settings_data

    def load_text_data(self):
        """Быстрая загрузка из кэша"""
        if self._cache is None:
            self._cache = self._load_settings() or {}
        return (self._cache.get("textData", ""), self._cache.get("aiData", ""))

    def _save_settings(self, data):
        """Сохранение настроек"""
        try:
            with open(self.settings_file, "w", encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Save error: {e}")

    def _load_settings(self):
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, "r", encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except (FileNotFoundError, json.JSONDecodeError):
            return {}


class Ai(QThread):
    result_ready = Signal(str)

    ERROR_MESSAGES = {
        'no_api': """<div style="display: inline-block; vertical-align: middle;">
            <span style="color: rgba(212, 255, 161, 0.5); margin-right: 8px;">[♻️]</span>
            <span style="color: rgba(255, 176, 231, 0.5); font-size: 18px; display: inline-block;">
                Вы забыли ввести <b>API</b> ключ в настройках!
            </span>
        </div>""",

        'error': """<div style="display: inline-block; vertical-align: middle;">
            <span style="color: red; margin-right: 8px;">[❌]</span>
            <span style="color: rgba(255, 176, 231, 0.5); font-size: 18px; display: inline-block;">
                Задание не было распознано или возникла ошибка!
            </span>
        </div>"""
    }

    def __init__(self, question_text, api_key, model):
        super().__init__()
        self.question_text = question_text
        self.api_key = api_key
        self.model = model
        self.point = "Реши задание кратко и по делу. Ответ оформи HTML: ответ, объяснение, код если нужно."

    def run(self):
        # Проверяем кастомные команды ПЕРЕД обращением к AI
        custom_response = check_custom_command(self.question_text)
        if custom_response:
            self.result_ready.emit(custom_response)
            return

        if not self.api_key:
            self.result_ready.emit(self.ERROR_MESSAGES['no_api'])
            return

        try:
            if not self.question_text.strip():
                ex, text = text_response()
                if not ex:
                    msg = f"{self.point}\n\n{text}"
                    result = AI_func(msg, self.api_key, self.model)
                else:
                    result = text
            else:
                msg = f"{self.point}\n\n{self.question_text}"
                result = AI_func(msg, self.api_key, self.model)

            self.result_ready.emit(result)
        except Exception as ex:
            print(f"AI error: {ex}")
            self.result_ready.emit(self.ERROR_MESSAGES['error'])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = OlympChampion()
    window.show()
    sys.exit(app.exec())
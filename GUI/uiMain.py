# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainMen.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QTextBrowser, QVBoxLayout, QWidget, QScrollArea)
import GUI.icon_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.setFixedSize(820, 777)
        MainWindow.setStyleSheet(u"background-color: rgba(60, 60, 60, 0.4);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background-color:rgba(0,0,0,0);")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 801, 761))
        self.main_layout = QVBoxLayout(self.verticalLayoutWidget)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.chat_container = QWidget(self.verticalLayoutWidget)
        self.chat_container.setObjectName(u"chat_container")
        self.chat_container.setStyleSheet(u"background-color: rgba(0,0,0,0);")
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setWidget(self.chat_container)
        self.main_layout.addWidget(self.scroll_area)
        self.horizontalLayoutWidget_2 = QWidget(self.chat_container)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(0, 0, 801, 761))
        self.ChatLayout = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.ChatLayout.setObjectName(u"ChatLayout")
        self.ChatLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_2 = QFrame(self.horizontalLayoutWidget_2)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setStyleSheet(u"background-color:rgba(0, 0, 0, 0);\n"
"border:0px;\n"
"border-radius: 20px;")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.answer = QTextBrowser(self.frame_2)
        self.answer.setObjectName(u"answer")
        self.answer.setEnabled(True)
        self.answer.setGeometry(QRect(0, 0, 801, 581))
        font = QFont()
        font.setFamilies([u"Inter 24pt SemiBold"])
        font.setPointSize(15)
        font.setBold(False)
        font.setItalic(False)
        self.answer.setFont(font)
        self.answer.setStyleSheet(u"QTextBrowser{\n"
"background-color:rgb(60, 60, 60);\n"
"border-top-left-radius: 25px;\n"
"border-top-right-radius: 25px;\n"
"border-bottom-left-radius: 0px;\n"
"border-bottom-right-radius: 0px;\n"
"border:0px;\n"
"color: #FFF;\n"
"font-weight: bold;\n"
"font: 63 15pt \"Inter 24pt SemiBold\";\n"
"}")
        self.horizontalLayoutWidget_4 = QWidget(self.frame_2)
        self.horizontalLayoutWidget_4.setObjectName(u"horizontalLayoutWidget_4")
        self.horizontalLayoutWidget_4.setGeometry(QRect(10, 580, 781, 141))
        self.KeyboardLayout = QHBoxLayout(self.horizontalLayoutWidget_4)
        self.KeyboardLayout.setObjectName(u"KeyboardLayout")
        self.KeyboardLayout.setContentsMargins(0, 0, 0, 0)
        self.chat_frame = QFrame(self.horizontalLayoutWidget_4)
        self.chat_frame.setObjectName(u"chat_frame")
        self.chat_frame.setStyleSheet(u"QFrame{\n"
"background-color:rgb(90, 90, 90);\n"
"border: 1px solid rgba(242, 248, 251, 1);\n"
"border-radius: 20px\n"
"}")
        self.chat_frame.setFrameShape(QFrame.StyledPanel)
        self.chat_frame.setFrameShadow(QFrame.Raised)
        self.Question = QLineEdit(self.chat_frame)
        self.Question.setObjectName(u"Question")
        self.Question.setGeometry(QRect(10, 10, 771, 131))
        self.Question.setFont(font)
        self.Question.setStyleSheet(u"QLineEdit{\n"
"background-color: rgba(0, 0, 0, 0);\n"
"border: 0px;\n"
"color: #FFF;\n"
"font: 63 15pt \"Inter 24pt SemiBold\";\n"
"}")
        self.Question.setEchoMode(QLineEdit.Normal)
        self.Question.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.ScreenButton = QPushButton(self.chat_frame)
        self.ScreenButton.setObjectName(u"ScreenButton")
        self.ScreenButton.setGeometry(QRect(10, 90, 41, 41))
        self.ScreenButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.ScreenButton.setStyleSheet(u"QPushButton{\n"
"background-color:rgba(0, 0, 0, 0);\n"
"border:2px solid rgba(138, 172, 255, 0.8);\n"
"border-radius:10px;\n"
"font-size: 18pt;\n"
"color: rgba(255,255,255,255);\n"
"}\n"
"QPushButton:hover{\n"
"background-color:rgba(138, 172, 255, 0.8);\n"
"}")
        icon = QIcon()
        icon.addFile(u":/icons/icons/auto-fix.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.ScreenButton.setIcon(icon)
        self.ScreenButton.setIconSize(QSize(35, 35))
        self.SettingsButton = QPushButton(self.chat_frame)
        self.SettingsButton.setObjectName(u"SettingsButton")
        self.SettingsButton.setGeometry(QRect(60, 90, 41, 41))
        self.SettingsButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.SettingsButton.setStyleSheet(u"QPushButton{\n"
"background-color:rgba(0, 0, 0, 0);\n"
"border:2px solid rgba(138, 172, 255, 0.8);\n"
"border-radius:10px;\n"
"font-size: 18pt;\n"
"color: rgba(255,255,255,255);\n"
"}\n"
"QPushButton:hover{\n"
"background-color:rgba(138, 172, 255, 0.8);\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/icons/icons/cogs.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.SettingsButton.setIcon(icon1)
        self.SettingsButton.setIconSize(QSize(35, 35))
        self.FindButton = QPushButton(self.chat_frame)
        self.FindButton.setObjectName(u"FindButton")
        self.FindButton.setGeometry(QRect(720, 80, 61, 51))
        self.FindButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.FindButton.setStyleSheet(u"QPushButton{\n"
"background-color:rgba(255, 255, 255, 0);\n"
"border-radius: 30px;\n"
"color: rgba(255,255,255,255);\n"
"}\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/icons/icons/arrow-up-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.FindButton.setIcon(icon2)
        self.FindButton.setIconSize(QSize(50, 50))

        self.KeyboardLayout.addWidget(self.chat_frame)

        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(320, 720, 161, 31))
        self.label.setStyleSheet(u"color: rgba(239, 242, 251, 0.6);\n"
"font: 0 16pt \"Inter Thin\";")
        self.frame = QFrame(self.frame_2)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(0, 579, 801, 181))
        self.frame.setStyleSheet(u"background-color:rgb(60, 60, 60);\n"
"border-bottom-left-radius: 25px;\n"
"border-bottom-right-radius: 25px;\n"
"border-top-left-radius: 0px;\n"
"border-top-right-radius: 0px;")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.frame.raise_()
        self.answer.raise_()
        self.horizontalLayoutWidget_4.raise_()
        self.label.raise_()

        self.ChatLayout.addWidget(self.frame_2)


        self.main_layout.addWidget(self.chat_container)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"AI Octopus", None))
        self.answer.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'Inter 24pt SemiBold'; font-size:15pt; font-weight:56; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
#if QT_CONFIG(whatsthis)
        self.Question.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
        self.Question.setText("")
        self.Question.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Write your question...", None))
        self.ScreenButton.setText("")
        self.SettingsButton.setText("")
        self.FindButton.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"AI Octopus ", None))
    # retranslateUi


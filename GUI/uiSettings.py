# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'setMen.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QLabel,
    QLineEdit, QMainWindow, QSizePolicy, QWidget)
import GUI.icon_rc

class Ui_SettingsMenu(object):
    def setupUi(self, SettingsMenu):
        if not SettingsMenu.objectName():
            SettingsMenu.setObjectName(u"SettingsMenu")
        SettingsMenu.resize(351, 217)
        SettingsMenu.setStyleSheet(u"background-color:rgb(60, 60, 60);\n"
"color: white;")
        self.centralwidget = QWidget(SettingsMenu)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(10, 10, 331, 201))
        self.frame.setStyleSheet(u"background-color:rgba(255,255,255,30);\n"
"border: 1px solid rgba(255,255,255,40);\n"
"border-radius: 7px;")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.API_KEY = QLineEdit(self.frame)
        self.API_KEY.setObjectName(u"API_KEY")
        self.API_KEY.setGeometry(QRect(30, 60, 281, 31))
        self.API_KEY.setStyleSheet(u"QLineEdit{\n"
"background-color:rgba(0, 0, 0, 0);\n"
"border: 1px solid rgba(239, 242, 251, 0.6);\n"
"border-radius: 10px;\n"
"font: 63 13pt \"Inter 24pt SemiBold\";\n"
"}")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(70, 30, 21, 21))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(20)
        font.setBold(False)
        self.label.setFont(font)
        self.label.setStyleSheet(u"QLabel{\n"
"width: 15px;\n"
"border:0px;\n"
"background-color: rgba(255,255,255,0);\n"
"}")
        self.label.setPixmap(QPixmap(u":/icons/icons/account.svg"))
        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(90, 110, 131, 21))
        self.label_2.setFont(font)
        self.label_2.setStyleSheet(u"QLabel{\n"
"width: 15px;\n"
"border:0px;\n"
"background-color: rgba(255,255,255,0);\n"
"}")
        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(100, 30, 111, 21))
        self.label_3.setFont(font)
        self.label_3.setStyleSheet(u"QLabel{\n"
"width: 15px;\n"
"border:0px;\n"
"background-color: rgba(255,255,255,0);\n"
"}")
        self.label_4 = QLabel(self.frame)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 110, 31, 21))
        self.label_4.setFont(font)
        self.label_4.setStyleSheet(u"QLabel{\n"
"width: 15px;\n"
"border:0px;\n"
"background-color: rgba(255,255,255,0);\n"
"}")
        self.label_4.setPixmap(QPixmap(u":/icons/icons/alien-outline.svg"))
        self.AIBox = QComboBox(self.frame)
        self.AIBox.addItem("")
        self.AIBox.addItem("")
        self.AIBox.addItem("")
        self.AIBox.addItem("")
        self.AIBox.addItem("")
        self.AIBox.setObjectName(u"AIBox")
        self.AIBox.setGeometry(QRect(30, 150, 281, 31))
        self.AIBox.setStyleSheet(u"QComboBox{\n"
"color: white;\n"
"font: 63 11pt \"Inter 28pt SemiBold\";\n"
"}")
        SettingsMenu.setCentralWidget(self.centralwidget)

        self.retranslateUi(SettingsMenu)

        QMetaObject.connectSlotsByName(SettingsMenu)
    # setupUi

    def retranslateUi(self, SettingsMenu):
        SettingsMenu.setWindowTitle(QCoreApplication.translate("SettingsMenu", u"Setings", None))
        SettingsMenu.setWindowFilePath("")
        self.API_KEY.setPlaceholderText(QCoreApplication.translate("SettingsMenu", u"API KEY", None))
        self.label.setText("")
        self.label_2.setText(QCoreApplication.translate("SettingsMenu", u"AI MODEL", None))
        self.label_3.setText(QCoreApplication.translate("SettingsMenu", u"API KEY", None))
        self.label_4.setText("")
        self.AIBox.setItemText(0, QCoreApplication.translate("SettingsMenu", u"TNG: DeepSeek R1T2 Chimera (free)", None))
        self.AIBox.setItemText(1, QCoreApplication.translate("SettingsMenu", u"DeepSeek: DeepSeek V3.1 (free)", None))
        self.AIBox.setItemText(2, QCoreApplication.translate("SettingsMenu", u"OpenAI: gpt-oss-120b (free)", None))
        self.AIBox.setItemText(3, QCoreApplication.translate("SettingsMenu", u"OpenAI: gpt-oss-20b (free)", None))
        self.AIBox.setItemText(4, QCoreApplication.translate("SettingsMenu", u"Google: Gemma 3n 2B (free)", None))

    # retranslateUi


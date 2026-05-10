# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'viewGneqMx.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QLCDNumber,
    QLabel, QLayout, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(500, 500)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.lbl_result = QLabel(self.widget)
        self.lbl_result.setObjectName(u"lbl_result")
        self.lbl_result.setGeometry(QRect(9, 9, 32, 16))
        self.lcdNumber = QLCDNumber(self.widget)
        self.lcdNumber.setObjectName(u"lcdNumber")
        self.lcdNumber.setGeometry(QRect(10, 30, 461, 111))
        self.lcdNumber.setDigitCount(25)
        self.lcdNumber.setSegmentStyle(QLCDNumber.SegmentStyle.Flat)
        self.lbl_error = QLabel(self.widget)
        self.lbl_error.setObjectName(u"lbl_error")
        self.lbl_error.setGeometry(QRect(10, 190, 148, 16))
        self.line = QFrame(self.widget)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(0, 240, 491, 16))
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.le_input = QLineEdit(self.widget)
        self.le_input.setObjectName(u"le_input")
        self.le_input.setGeometry(QRect(10, 290, 461, 51))
        self.btn_add = QPushButton(self.widget)
        self.btn_add.setObjectName(u"btn_add")
        self.btn_add.setGeometry(QRect(20, 380, 121, 51))
        self.btn_reset = QPushButton(self.widget)
        self.btn_reset.setObjectName(u"btn_reset")
        self.btn_reset.setGeometry(QRect(330, 380, 121, 51))
        self.pushButton = QPushButton(self.widget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(170, 380, 131, 51))

        self.gridLayout.addWidget(self.widget, 1, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Add/Subtract Calculator", None))
        self.lbl_result.setText(QCoreApplication.translate("MainWindow", u"Result", None))
        self.lbl_error.setText(QCoreApplication.translate("MainWindow", u"error messages appear here", None))
        self.le_input.setText(QCoreApplication.translate("MainWindow", u"Enter a number", None))
        self.btn_add.setText(QCoreApplication.translate("MainWindow", u"+ Add", None))
        self.btn_reset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"- Sub", None))
    # retranslateUi


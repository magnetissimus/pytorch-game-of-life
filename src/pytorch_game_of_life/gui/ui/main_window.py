################################################################################
# Form generated from reading UI file 'main_window.ui'
##
# Created by: Qt User Interface Compiler version 6.11.1
##
# WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (
    QCoreApplication,
    QDate,
    QDateTime,
    QLocale,
    QMetaObject,
    QObject,
    QPoint,
    QRect,
    QSize,
    QTime,
    QUrl,
    Qt,
)
from PySide6.QtGui import (
    QBrush,
    QColor,
    QConicalGradient,
    QCursor,
    QFont,
    QFontDatabase,
    QGradient,
    QIcon,
    QImage,
    QKeySequence,
    QLinearGradient,
    QPainter,
    QPalette,
    QPixmap,
    QRadialGradient,
    QTransform,
)
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenuBar,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)


class Ui_MainWindow:
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(873, 608)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName("widget")

        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget_drag_dop = QWidget(self.centralwidget)
        self.widget_drag_dop.setObjectName(u"widget_drag_dop")

        self.verticalLayout_2.addWidget(self.widget_drag_dop)

        self.button_random = QPushButton(self.centralwidget)
        self.button_random.setObjectName("button_random")

        self.verticalLayout_2.addWidget(self.button_random)

        self.button_clear = QPushButton(self.centralwidget)
        self.button_clear.setObjectName("button_clear")

        self.verticalLayout_2.addWidget(self.button_clear)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName("formLayout")
        self.label_size_pxl = QLabel(self.centralwidget)
        self.label_size_pxl.setObjectName("label_size_pxl")

        self.formLayout.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.label_size_pxl
        )

        self.size_pxl = QSpinBox(self.centralwidget)
        self.size_pxl.setObjectName("size_pxl")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.size_pxl)

        self.label_horizontal_pxl = QLabel(self.centralwidget)
        self.label_horizontal_pxl.setObjectName("label_horizontal_pxl")

        self.formLayout.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.label_horizontal_pxl
        )

        self.horizontal_pxl = QSpinBox(self.centralwidget)
        self.horizontal_pxl.setObjectName("horizontal_pxl")

        self.formLayout.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.horizontal_pxl
        )

        self.label_vertical_pxl = QLabel(self.centralwidget)
        self.label_vertical_pxl.setObjectName("label_vertical_pxl")

        self.formLayout.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.label_vertical_pxl
        )

        self.vertical_pxl = QSpinBox(self.centralwidget)
        self.vertical_pxl.setObjectName("vertical_pxl")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.vertical_pxl)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName("label_3")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.frequency_hz = QDoubleSpinBox(self.centralwidget)
        self.frequency_hz.setObjectName("frequency_hz")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.frequency_hz)

        self.verticalLayout_2.addLayout(self.formLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.button_start = QPushButton(self.centralwidget)
        self.button_start.setObjectName("button_start")

        self.horizontalLayout.addWidget(self.button_start)

        self.button_stop = QPushButton(self.centralwidget)
        self.button_stop.setObjectName("button_stop")

        self.horizontalLayout.addWidget(self.button_stop)

        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.gridLayout.addLayout(self.verticalLayout_2, 0, 1, 1, 1)

        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName("menubar")
        self.menubar.setGeometry(QRect(0, 0, 873, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)

    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate("MainWindow", "MainWindow", None)
        )
        self.button_random.setText(
            QCoreApplication.translate("MainWindow", "Random", None)
        )
        self.button_clear.setText(
            QCoreApplication.translate("MainWindow", "Clear", None)
        )
        self.label_size_pxl.setText(
            QCoreApplication.translate("MainWindow", "pixel size", None)
        )
        self.label_horizontal_pxl.setText(
            QCoreApplication.translate("MainWindow", "horizontal pixel", None)
        )
        self.label_vertical_pxl.setText(
            QCoreApplication.translate("MainWindow", "vertical pixel", None)
        )
        self.label_3.setText(
            QCoreApplication.translate("MainWindow", "frequency (Hz)", None)
        )
        self.button_start.setText(
            QCoreApplication.translate("MainWindow", "Start", None)
        )
        self.button_stop.setText(QCoreApplication.translate("MainWindow", "Stop", None))

    # retranslateUi

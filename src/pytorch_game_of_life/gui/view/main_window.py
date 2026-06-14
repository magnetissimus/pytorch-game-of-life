from PySide6.QtWidgets import QMainWindow, QScrollArea, QSizePolicy
from PySide6.QtCore import Qt
from pytorch_game_of_life.gui.ui.main_window import Ui_MainWindow
from pytorch_game_of_life.gui.view.game_of_life_grid import GameOfLifeGrid


class MainWindow(QMainWindow):
    def __init__(self, viewmodel) -> None:
        super().__init__()
        self.viewmodel = viewmodel
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Remove all margins and spacing
        self.ui.centralwidget.layout().setContentsMargins(0, 0, 0, 0)
        self.ui.centralwidget.layout().setSpacing(0)
        self.ui.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.ui.gridLayout.setSpacing(0)

        # Configure spinboxes
        self.ui.size_pxl.setMinimum(1)
        self.ui.size_pxl.setMaximum(5)
        self.ui.size_pxl.setValue(5)

        self.ui.horizontal_pxl.setMinimum(3)
        self.ui.horizontal_pxl.setMaximum(2**31 - 1)
        self.ui.horizontal_pxl.setValue(100)

        self.ui.vertical_pxl.setMinimum(3)
        self.ui.vertical_pxl.setMaximum(2**31 - 1)
        self.ui.vertical_pxl.setValue(100)

        self.ui.frequency_hz.setMinimum(0.001)
        self.ui.frequency_hz.setValue(1.0)

        # Create scroll area
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(False)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.scroll_area.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )

        # Create grid widget
        self.grid_widget = GameOfLifeGrid(
            self.scroll_area, rows=100, cols=100, cell_size=5
        )
        self.grid_widget.setSizePolicy(
            QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed
        )
        self.scroll_area.setWidget(self.grid_widget)

        # Replace widget with scroll area in layout
        self.ui.gridLayout.replaceWidget(self.ui.widget, self.scroll_area)
        self.ui.widget.deleteLater()

        # Let scroll area expand in both directions
        self.ui.gridLayout.setColumnStretch(0, 1)
        self.ui.gridLayout.setRowStretch(0, 1)

        # Connect signals
        self.ui.button_random.clicked.connect(self.viewmodel.on_random_clicked)
        self.ui.button_clear.clicked.connect(self.viewmodel.on_clear_clicked)
        self.ui.button_start.clicked.connect(self.viewmodel.on_start_clicked)
        self.ui.button_stop.clicked.connect(self.viewmodel.on_stop_clicked)

        self.ui.size_pxl.valueChanged.connect(self.viewmodel.on_pixel_size_changed)
        self.ui.horizontal_pxl.valueChanged.connect(
            self.viewmodel.on_horizontal_changed
        )
        self.ui.vertical_pxl.valueChanged.connect(self.viewmodel.on_vertical_changed)
        self.ui.frequency_hz.valueChanged.connect(self.viewmodel.on_frequency_changed)

        self.grid_widget.pixel_clicked.connect(self.viewmodel.set_pixel)
        self.viewmodel.grid_updated.connect(self.grid_widget.set_grid)

        # Initialize and resize window to grid
        self.viewmodel.initialize_grid(100, 100, 5)
        self.resize(
            self.grid_widget.width() + self.ui.verticalLayout_2.sizeHint().width() + 20,
            max(self.grid_widget.height(), self.ui.verticalLayout_2.sizeHint().height())
            + 40,
        )

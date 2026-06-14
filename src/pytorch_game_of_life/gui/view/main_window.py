from PySide6.QtWidgets import (
    QMainWindow,
    QScrollArea,
    QSizePolicy,
    QWidget,
    QVBoxLayout,
    QLabel,
)
from PySide6.QtCore import Qt
from pytorch_game_of_life.gui.ui.main_window import Ui_MainWindow
from pytorch_game_of_life.gui.view.game_of_life_grid import GameOfLifeGrid
from pytorch_game_of_life.gui.view.pattern_preview import PatternPreviewWidget
from pytorch_game_of_life.gui.view.patterns import PATTERNS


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

        self.ui.frequency_hz.setMaximum(1000.0)
        self.ui.frequency_hz.setMinimum(0.001)
        self.ui.frequency_hz.setValue(10.0)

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

        # Setup pattern palette
        if self.ui.widget_drag_dop.layout() is not None:
            QWidget().setLayout(self.ui.widget_drag_dop.layout())

        self.pattern_scroll = QScrollArea(self.ui.widget_drag_dop)
        self.pattern_scroll.setWidgetResizable(True)
        self.pattern_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.pattern_scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        self.pattern_container = QWidget()
        self.pattern_layout = QVBoxLayout(self.pattern_container)
        self.pattern_layout.setContentsMargins(2, 2, 2, 2)
        self.pattern_layout.setSpacing(5)

        for name in PATTERNS:
            preview = PatternPreviewWidget(name, cell_size=10)
            label = QLabel(name)
            label.setAlignment(Qt.AlignCenter)
            container = QWidget()
            container_layout = QVBoxLayout(container)
            container_layout.setContentsMargins(0, 0, 0, 0)
            container_layout.addWidget(preview)
            container_layout.addWidget(label)
            self.pattern_layout.addWidget(container)

        self.pattern_scroll.setWidget(self.pattern_container)

        main_layout = QVBoxLayout(self.ui.widget_drag_dop)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.pattern_scroll)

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
        self.grid_widget.pattern_placed.connect(self.viewmodel.place_pattern)
        self.viewmodel.grid_updated.connect(self.grid_widget.set_grid)
        self.viewmodel.on_frequency_changed(self.ui.frequency_hz.value())

        # Initialize and resize window to grid
        self.viewmodel.initialize_grid(100, 100, 5)
        self.resize(
            self.grid_widget.width() + self.ui.verticalLayout_2.sizeHint().width() + 20,
            max(self.grid_widget.height(), self.ui.verticalLayout_2.sizeHint().height())
            + 40,
        )
        self.viewmodel.model._current_interval_ms = max(
            1, int(1000 / self.ui.frequency_hz.value())
        )

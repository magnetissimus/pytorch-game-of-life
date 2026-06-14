from __future__ import annotations
from typing import Optional
from PySide6.QtCore import QObject, Signal, QTimer, Slot


class SimulationWorker(QObject):
    """Worker class that emits step requests at regular intervals."""

    step_requested = Signal()

    def __init__(self, interval_ms: int = 1000) -> None:
        """
        Initialize the simulation worker.

        Args:
            interval_ms: Time interval between steps in milliseconds
        """
        super().__init__(None)
        self.interval_ms = interval_ms
        self._timer: Optional[QTimer] = None
        self._running: bool = False

    def run(self) -> None:
        """Start the timer and begin emitting step requests."""
        self._timer = QTimer()
        self._timer.timeout.connect(self._on_timeout)
        self._running = True
        self._timer.start(self.interval_ms)

    @Slot(bool)
    def set_running(self, running: bool) -> None:
        """
        Start or stop the timer based on the running state.

        Args:
            running: Whether the simulation should be running
        """
        if running and not self._running:
            self._timer.start(self.interval_ms)
        elif not running and self._running:
            self._timer.stop()
        self._running = running

    @Slot(int)
    def set_interval(self, interval_ms: int) -> None:
        """
        Set the time interval between steps.

        Args:
            interval_ms: New interval in milliseconds
        """
        self.interval_ms = interval_ms
        if self._running:
            self._timer.setInterval(self.interval_ms)

    def _on_timeout(self) -> None:
        """Emit a step request when the timer times out."""
        self.step_requested.emit()

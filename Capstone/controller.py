import os
from PySide6.QtWidgets import QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

from model import CalculatorModel


class CalculatorController:
    def __init__(self) -> None:
        self.model = CalculatorModel()
        self.window = self._load_ui()
        self._connect_signals()
        self._update_display()
        
    # UI loading

    def _load_ui(self) -> QMainWindow:
        ui_path = os.path.join(os.path.dirname(__file__), "view.ui")

        ui_file = QFile(ui_path)
        if not ui_file.open(QIODevice.ReadOnly):
            raise FileNotFoundError(f"Cannot open UI file: {ui_path}")

        loader = QUiLoader()
        window = loader.load(ui_file)
        ui_file.close()

        if window is None:
            raise RuntimeError(f"QUiLoader failed: {loader.errorString()}")

        return window

    # Signal to slot wiring
    
    def _connect_signals(self) -> None:
        self.window.btn_add.clicked.connect(self._on_add)
        self.window.btn_subtract.clicked.connect(self._on_subtract)
        self.window.btn_reset.clicked.connect(self._on_reset)

    # Slots

    def _on_add(self) -> None:
        value = self._read_input()
        if value is None:
            return
        self.model.add(value)
        self._update_display()
        self._clear_input()

    def _on_subtract(self) -> None:
        value = self._read_input()
        if value is None:
            return
        self.model.subtract(value)
        self._update_display()
        self._clear_input()

    def _on_reset(self) -> None:
        self.model.reset()
        self._update_display()
        self._clear_input()
        self.window.lbl_error.setText("")   # clear any error message

    # Helpers

    def _read_input(self) -> float | None:
        raw = self.window.input_value.text()
        try:
            return self.model.parse(raw)
        except ValueError as exc:
            self.window.lbl_error.setText(f"Invalid input: {exc}")
            return None

    def _update_display(self) -> None:
        self.window.lbl_error.setText("")   # clear previous error
        result = self.model.result
        
        # Show integer-style if the value is a whole number
        
        if result == int(result):
            self.window.lbl_result.display(str(int(result)))
        else:
            self.window.lbl_result.display(f"{result:.6g}")

    def _clear_input(self) -> None:
        self.window.input_value.clear()

    # API

    def show(self) -> None:
        self.window.show()

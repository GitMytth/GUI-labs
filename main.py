import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit
from PyQt5.QtCore import pyqtSignal


class CurrencyConverter(QWidget):
    usd_updated = pyqtSignal(float)
    eur_updated = pyqtSignal(float)
    rub_updated = pyqtSignal(float)

    def __init__(self):
        super().__init__()

        self.usd_to_eur = 0.86
        self.usd_to_rub = 81.0
        self.eur_to_usd = 1.0 / self.usd_to_eur
        self.eur_to_rub = self.usd_to_rub / self.usd_to_eur
        self.rub_to_usd = 1.0 / self.usd_to_rub
        self.rub_to_eur = 1.0 / self.eur_to_rub

        self.initUI()
        self.connect_signals()

    def initUI(self):
        layout = QVBoxLayout()

        self.usd_input = QLineEdit()
        self.eur_input = QLineEdit()
        self.rub_input = QLineEdit()

        self.usd_input.setPlaceholderText("USD")
        self.eur_input.setPlaceholderText("EUR")
        self.rub_input.setPlaceholderText("RUB")

        layout.addWidget(self.usd_input)
        layout.addWidget(self.eur_input)
        layout.addWidget(self.rub_input)

        self.setLayout(layout)
        self.setWindowTitle('Currency Converter')

    def connect_signals(self):
        self.usd_input.textChanged.connect(self.on_usd_changed)
        self.eur_input.textChanged.connect(self.on_eur_changed)
        self.rub_input.textChanged.connect(self.on_rub_changed)

        self.usd_updated.connect(self.update_from_usd)
        self.eur_updated.connect(self.update_from_eur)
        self.rub_updated.connect(self.update_from_rub)

    def on_usd_changed(self, text):
        if not text:
            self.eur_updated.emit(0)
            self.rub_updated.emit(0)
            return

        if self.usd_input.hasFocus():
            try:
                value = float(text)
                self.usd_updated.emit(value)
            except ValueError:
                pass

    def on_eur_changed(self, text):
        if not text:
            self.usd_updated.emit(0)
            self.rub_updated.emit(0)
            return

        if self.eur_input.hasFocus():
            try:
                value = float(text)
                self.eur_updated.emit(value)
            except ValueError:
                pass

    def on_rub_changed(self, text):
        if not text:
            self.usd_updated.emit(0)
            self.eur_updated.emit(0)
            return

        if self.rub_input.hasFocus():
            try:
                value = float(text)
                self.rub_updated.emit(value)
            except ValueError:
                pass

    def update_from_usd(self, value):
        if value == 0:
            self.eur_input.clear()
            self.rub_input.clear()
        else:
            self.eur_input.setText(f"{value * self.usd_to_eur:.2f}")
            self.rub_input.setText(f"{value * self.usd_to_rub:.2f}")

    def update_from_eur(self, value):
        if value == 0:
            self.usd_input.clear()
            self.rub_input.clear()
        else:
            self.usd_input.setText(f"{value * self.eur_to_usd:.2f}")
            self.rub_input.setText(f"{value * self.eur_to_rub:.2f}")

    def update_from_rub(self, value):
        if value == 0:
            self.usd_input.clear()
            self.eur_input.clear()
        else:
            self.usd_input.setText(f"{value * self.rub_to_usd:.2f}")
            self.eur_input.setText(f"{value * self.rub_to_eur:.2f}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    converter = CurrencyConverter()
    converter.show()
    sys.exit(app.exec_())
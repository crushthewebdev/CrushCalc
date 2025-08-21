import sys
from functools import partial

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QGridLayout, QPushButton

WINDOW_SIZE = 500
DISPLAY_HEIGHT = 50
BUTTON_SIZE = 80

def evaluate(expression):
    try:
        result = str(eval(expression, {}, {}))
    except Exception:
        result = "ERROR"

    return result

class CrushCalcController:
    def __init__(self):
        pass

class CrushCalcWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CrushCalc")
        self.setFixedSize(WINDOW_SIZE, WINDOW_SIZE)
        self.generalLayout = QVBoxLayout()
        centralWidget = QWidget(self)
        centralWidget.setLayout(self.generalLayout)
        self.setCentralWidget(centralWidget)
        self._createDisplay()
        self._createButtons()

    def _createDisplay(self):
        self.display = QLineEdit()
        self.display.setFixedHeight(DISPLAY_HEIGHT)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFont(QFont("times", 16))
        self.display.setReadOnly(True)
        self.generalLayout.addWidget(self.display)

    def onPress(self, expression):
        self.display.setText(self.display.text() + expression)

    def onClear(self):
        self.display.setText(None)

    def onCalculate(self):
        ans = evaluate(self.display.text())
        self.display.setText(ans)

    def _createButtons(self):
        self.buttonMap = {}
        buttonsLayout = QGridLayout()
        keyBoard = [
            ["7", "8", "9", "/", "C"],
            ["4", "5", "6", "*", "("],
            ["1", "2", "3", "-", ")"],
            ["0", "+/-", ".", "+", "="],
        ]

        for row, keys in enumerate(keyBoard):
            for col, key in enumerate(keys):
                self.buttonMap[key] = QPushButton(key)
                self.buttonMap[key].setFixedSize(BUTTON_SIZE, BUTTON_SIZE)
                self.buttonMap[key].setFont(QFont('Times', 20))
                if key == "=":
                    self.buttonMap[key].clicked.connect(self.onCalculate)
                elif key == "C":
                    self.buttonMap[key].clicked.connect(self.onClear)
                else:
                    self.buttonMap[key].clicked.connect(partial(self.onPress, key))
                buttonsLayout.addWidget(self.buttonMap[key], row, col)

        self.generalLayout.addLayout(buttonsLayout)


def main():
    app = QApplication([])
    window = CrushCalcWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QRadioButton
from PyQt6 import uic


# 1 Задание
class RFlag(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi("Redflag.ui", self)

        self.setFixedSize(self.size())

        self.pushButton.clicked.connect(self.draw)

    def draw(self):
        # Получаем все RadioButton из каждой группы
        top_buttons = self.topGroup.findChildren(QRadioButton)
        middle_buttons = self.middleGroup.findChildren(QRadioButton)
        bottom_buttons = self.bottomGroup.findChildren(QRadioButton)

        top_color = self.get_checked_color(top_buttons)
        middle_color = self.get_checked_color(middle_buttons)
        bottom_color = self.get_checked_color(bottom_buttons)

        result = f"{top_color}, {middle_color}, {bottom_color}"
        self.resultLabel.setText(result)

    def get_checked_color(self, radio_buttons):
        for button in radio_buttons:
            if button.isChecked():
                return button.text()
        return "Не выбран"


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RFlag()
    window.show()
    sys.exit(app.exec())

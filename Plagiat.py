import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

# 5 Задание
class Plagiat(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('Plagiat.ui', self)

        self.checkButton.clicked.connect(self.check_plagiarism)

        self.statusbar = self.findChild(QtWidgets.QStatusBar, 'statusbar')

    def check_plagiarism(self):
        text1 = self.textEdit1.toPlainText().strip()
        text2 = self.textEdit2.toPlainText().strip()
        threshold = self.thresholdSpinBox.value()

        if not text1 or not text2:
            self.show_result("Введите текст в оба поля!", "red")
            return

        # Расчет схожести
        similarity = self.calculate_similarity(text1, text2)

        if similarity >= threshold:
            self.show_result(f"Обнаружен плагиат! Сходство: {similarity:.2%}", "red")
        else:
            self.show_result(f"Плагиат не обнаружен. Сходство: {similarity:.2%}", "green")

    def calculate_similarity(self, text1, text2):
        # Приводим к нижнему регистру и разбиваем на слова
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())

        # Проверка на пустые множества
        if not words1 or not words2:
            return 0.0

        # Рассчитываем коэффициент Жаккара
        intersection = words1.intersection(words2)
        union = words1.union(words2)

        return len(intersection) / len(union)

    def show_result(self, message, color):
        self.statusbar.showMessage(message)

        # Устанавливаем цвет фона
        if color == "red":
            self.statusbar.setStyleSheet("""
                QStatusBar {
                    background-color: #ffcccc;
                    color: #990000;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
        elif color == "green":
            self.statusbar.setStyleSheet("""
                QStatusBar {
                    background-color: #ccffcc;
                    color: #006600;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
        else:
            self.statusbar.setStyleSheet("")


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Plagiat()
    window.show()
    sys.exit(app.exec())
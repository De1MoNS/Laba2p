import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import QDateTime

# 2 Задание
class Dplanner(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('Dplanner.ui', self)

        self.timeEdit.setTime(QDateTime.currentDateTime().time())

        self.addButton.clicked.connect(self.add_event)

        # Список для хранения событий
        self.events = []

    def add_event(self):
        event_name = self.eventNameEdit.text().strip()
        event_date = self.calendar.selectedDate()
        event_time = self.timeEdit.time()

        # Проверяем, что название не пустое
        if not event_name:
            return

        # Создаем строку события
        date_str = event_date.toString("dd.MM.yyyy")
        time_str = event_time.toString("HH:mm")
        event_text = f"{date_str} {time_str} - {event_name}"

        self.events.append(event_text)

        self.events.sort()
        self.eventsList.clear()
        self.eventsList.addItems(self.events)

        # Очищаем поле ввода
        self.eventNameEdit.clear()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Dplanner()
    window.show()
    app.exec()
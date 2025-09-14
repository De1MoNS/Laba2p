import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

# 3 Задание
class Notebook(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('Notebook.ui', self)
        self.contacts = {}
        self.addButton.clicked.connect(self.add_contact)
        self.deleteButton.clicked.connect(self.delete_contact)
        self.nameInput.returnPressed.connect(self.add_contact)

    def add_contact(self):
        name, phone = self.nameInput.text().strip(), self.phoneInput.text().strip()
        if name and phone:
            self.contacts[name] = phone
            self.update_list()
            self.nameInput.clear(), self.phoneInput.clear()
            self.nameInput.setFocus()
        else: QMessageBox.warning(self, "Ошибка", "Заполните все поля!")

    def delete_contact(self):
        if item := self.contactsList.currentItem():
            name = item.text().split(":")[0]
            if QMessageBox.question(self, "Удаление", f"Удалить {name}?") == QMessageBox.StandardButton.Yes:
                del self.contacts[name]
                self.update_list()

    def update_list(self):
        self.contactsList.clear()
        for name, phone in sorted(self.contacts.items()):
            self.contactsList.addItem(f"{name}: {phone}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Notebook()
    window.show()
    sys.exit(app.exec())
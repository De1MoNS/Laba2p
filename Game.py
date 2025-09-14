import sys
from PyQt6 import QtWidgets, QtCore, uic

# 4 Задание
class Game:
    def __init__(self):
        self.ui = uic.loadUi('Game.ui')

        self.total_stones = 0
        self.current_stones = 0
        self.game_active = False


        self.ui.takeButton.clicked.connect(self.player_turn)
        self.ui.newGameButton.clicked.connect(self.start_new_game)

        self.update_interface()

    def start_new_game(self):
        self.total_stones = self.ui.newGameInput.value()
        self.current_stones = self.total_stones
        self.game_active = True

        self.ui.messageLabel.setText("Ваш ход")
        self.update_interface()

    def player_turn(self):
        if not self.game_active:
            return

        stones_to_take = self.ui.stonesInput.value()

        if stones_to_take > self.current_stones:
            self.ui.messageLabel.setText(f"Можно взять до {self.current_stones}")
            return

        self.current_stones -= stones_to_take
        self.ui.stonesLabel.setText(f"Камней на столе: {self.current_stones}")

        if self.current_stones == 0:
            self.ui.messageLabel.setText("Вы выиграли!")
            self.game_active = False
            return

        QtCore.QTimer.singleShot(500, self.computer_turn)

    def computer_turn(self):
        if not self.game_active:
            return

        # Выигрышная стратегия
        stones_to_take = self.current_stones % 4
        if stones_to_take == 0:
            stones_to_take = 1

        stones_to_take = min(stones_to_take, self.current_stones)
        self.current_stones -= stones_to_take

        self.ui.stonesLabel.setText(f"Камней на столе: {self.current_stones}")
        self.ui.messageLabel.setText(f"Компьютер взял {stones_to_take} камней")

        if self.current_stones == 0:
            self.ui.messageLabel.setText("Компьютер выиграл!")
            self.game_active = False

    def update_interface(self):
        self.ui.stonesLabel.setText(f"Камней на столе: {self.current_stones}")
        self.ui.takeButton.setEnabled(self.game_active and self.current_stones > 0)
        self.ui.stonesInput.setEnabled(self.game_active and self.current_stones > 0)

        max_val = min(3, self.current_stones)
        self.ui.stonesInput.setMaximum(max_val)
        if self.ui.stonesInput.value() > max_val and max_val > 0:
            self.ui.stonesInput.setValue(max_val)

    def show(self):
        self.ui.show()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    game = Game()
    game.show()
    sys.exit(app.exec())

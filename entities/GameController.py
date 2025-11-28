from entities.Observer import Observer

class GameController:
    def __init__(self):
        self.__symbol = "x"
        self.countWinX = 0
        self.countWinO = 0
        Observer.add_game_controller(self)

    def setSymbol(self, symbol):
        if symbol == "x" or symbol == "o":
            self.__symbol = symbol

    def getSymbol(self):
        return self.__symbol

    def increaseWinX(self):
        self.countWinX += 1
    def increaseWinO(self):
        self.countWinO += 1

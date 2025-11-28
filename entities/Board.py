from pygame import _sprite as sprite
from entities.block import Block
from entities.Config import Config
from entities.Observer import Observer

class Board:
    def __init__(self):
        self.mapMark = [
            ["", "", ""],
            ["", "", ""],
            ["", "", ""]
        ]
        self.all_sprites = sprite.Group()
        self.win = [False, ""]
        self.__create()

        # used to observer all block in game
        Observer.block_observers.append(self)

    # Set all block
    def __create(self):
        for line in range(len(self.mapMark)):
            for column in range(len(self.mapMark[line])):
                pos = (Config.blockDimensions[0] * column, Config.blockDimensions[1] * line)
                block = Block(pos)
                self.all_sprites.add(block)

    # responsible for check victory and update block sprite images
    def update(self, gameController):
        if not self.win[0]:
            self.all_sprites.update(gameController)

            for line in self.mapMark:
                if line == ['o','o', 'o'] or line == ['x','x', 'x']:
                    self.win = [True, line[0]]
                    Observer.increaseWinPoints(line[0])
                    return

            for collum in range(3):
                if [self.mapMark[0][collum], self.mapMark[1][collum], self.mapMark[2][collum]] in [['o','o', 'o'], ['x','x', 'x']]:
                    self.win = [True, self.mapMark[0][collum]]
                    Observer.increaseWinPoints(self.mapMark[0][collum])
                    return

            diagonalR = [self.mapMark[0][0], self.mapMark[1][1], self.mapMark[2][2]]
            diagonalL = [self.mapMark[0][2], self.mapMark[1][1], self.mapMark[2][0]]
            if diagonalR in [['o', 'o', 'o'], ['x', 'x', 'x']] or diagonalL in [['o', 'o', 'o'], ['x', 'x', 'x']]:
                self.win = [True, self.mapMark[1][1]]
                Observer.increaseWinPoints(self.mapMark[1][1])
                return

    def draw(self, display):
        self.all_sprites.draw(display)

    def alert(self, block_marked, pos):
        self.mapMark[pos[1]][pos[0]] = block_marked

    def resetGame(self):
        self.win = [False, ""]
        Observer.reset_blocks()
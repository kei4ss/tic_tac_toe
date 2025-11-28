from pygame import mouse as pg_mouse
from pygame import _sprite as sprite

from entities.GameController import GameController
from entities.Config import Config
from entities.Observer import Observer

class Block (sprite.Sprite):
    def __init__(self, pos:tuple[int, int]):
        sprite.Sprite.__init__(self)
        self.image = Config.block_images_storaged['blanck']
        self.rect = self.image.get_rect()
        self.rect.topleft = (pos[0], pos[1])

        self.marked = ""
        self.boardPos = (pos[0] // Config.blockDimensions[0], pos[1] // Config.blockDimensions[1])

        Observer.insert_block_want_be_observed(self)


    def update(self, gameController:GameController) -> None:
        mouse_pos = pg_mouse.get_pos()

        if not self.marked:
            if self.rect.collidepoint(mouse_pos):
                self.image = Config.block_images_storaged['selected']

                if pg_mouse.get_pressed()[0]:
                    self.marked = gameController.getSymbol()
                    self.image = Config.block_images_storaged[self.marked]
                    Observer.block_alert(self.marked, self.boardPos)
                    gameController.setSymbol("o" if gameController.getSymbol() == "x" else "x")

            else:
                self.image = Config.block_images_storaged['blanck']

    def reset(self):
        self.marked = ""
        Observer.block_alert(self.marked, self.boardPos)
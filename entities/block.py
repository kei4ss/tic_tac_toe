import pygame

gameImages = {
    'blanck': pygame.image.load("source/img/blanck.png")
}

class Block (pygame.sprite.Sprite):
    def __init__(self, pos:tuple[int, int]):
        pygame.sprite.Sprite.__init__(self)
        self.image = gameImages['blanck']
        self.rect = self.image.get_rect()
        self.rect.topleft = (pos[0], pos[1])
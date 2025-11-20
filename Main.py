import pygame
from entities.block import Block
pygame.init()

display = pygame.display.set_mode((450, 600))
running = True

blockDimensions = (150, 150)
map = [
    [0,0,0],
    [0,0,0],
    [0,0,0]
]

all_sprites = pygame.sprite.Group()

def drawBlocks():
    global map, all_sprites
    for line in range(len(map)):
        for column in range(len(map[line])):
            pos = (blockDimensions[0]*line, blockDimensions[1]*column)
            block = Block(pos)
            all_sprites.add(block)

drawBlocks()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.draw(display)
    pygame.display.update()

pygame.quit()
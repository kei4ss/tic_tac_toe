import pygame
from entities.Board import Board
from entities.GameController import GameController
from entities.Config import Config
pygame.init()

display = pygame.display.set_mode((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
pygame.display.set_caption('Jogo da velha - Miqueias edition')
gameController = GameController()
board = Board()

# Font object
font = pygame.font.SysFont('comicsans', 20)
front_score = pygame.font.SysFont('comicsans', 15)

# Text object
text_pressEnter = font.render(f"Press SPACE to reset", True, (255, 0, 0), (0, 0, 0))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    display.fill((0, 0, 0))

    # Current player text render
    text_currentPlayer = font.render(f"Current Player {gameController.getSymbol()}", True, (255, 0, 0), (0, 0, 0))
    display.blit(text_currentPlayer, (10, 600 - 150))

    # scoreText
    text_score_lines = [
        f"{'Mark':^7}| {'Points':^10}",
        f"{'-'*20}",
        f"{'O':^10}| {gameController.countWinO:^10}",
        f"{'-' * 20}",
        f"{'X':^10}| {gameController.countWinX:^10}"
    ]
    y_text_score_lines = Config.SCREEN_HEIGHT - 140
    for line in text_score_lines:
        print(y_text_score_lines)
        text_score_line = front_score.render(line, True, (255, 0, 0), (0, 0, 0))
        display.blit(text_score_line, (Config.SCREEN_WIDTH - 170, y_text_score_lines))
        y_text_score_lines += 20

    # Check win
    if board.win[0]:
        text_winPlayer = font.render(f"The player {board.win[1]} win!", True, (255, 0, 0))
        display.blit(text_winPlayer, (10, 600 - 80))

    # Rest game
    display.blit(text_pressEnter, (10, 600 - 120))
    if pygame.key.get_pressed()[pygame.K_SPACE]:
        board.resetGame()

    board.draw(display)
    board.update(gameController)
    pygame.display.update()

pygame.quit()
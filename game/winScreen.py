import pygame
import sys
from .config import getFontLevelLabel, getMenuScale, getFontButton, getGameTime
from .menuUtils import drawMenu, checkMenuHover, checkMenuEvents, screenMiddleY
from .menuLayouts import getWinScreenLayout
quitWinScreen = False

def closeWinScreen():
    global quitWinScreen
    quitWinScreen = True

def checkEvents(events: list[pygame.event.Event]):
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                closeWinScreen()

def showWinScreen(screen: pygame.Surface, clock: pygame.time.Clock, level: int):
    global quitWinScreen
    layout = getWinScreenLayout()
    time = getGameTime()
    parsedTime = f'{str(time // 1000 // 60)}:{str(time // 1000 - time // 1000 // 60 * 60).zfill(2)}:{str(time - time // 1000 * 1000).zfill(3)}'

    while True:
        clock.tick(60)
        screen.fill('#353540')
        checkMenuHover(layout)

        drawMenu(screen, layout)
        fontLevelLabel = getFontLevelLabel()
        fontTimer = getFontButton()

        levelLabel = fontLevelLabel.render(f'Level {level + 1} complete', False, pygame.Color(255, 255, 255))
        levelLabelRect = levelLabel.get_rect(center=(screen.get_width() / 2, (screenMiddleY(1) - 1) * getMenuScale()))

        timerLabel = fontTimer.render(f'Time: {parsedTime}', True, pygame.Color(255, 255, 255))
        timerLabelRect = timerLabel.get_rect(center=(screen.get_width() / 2, (screenMiddleY(1) + 1) * getMenuScale()))

        screen.blit(levelLabel, levelLabelRect)
        screen.blit(timerLabel, timerLabelRect)

        pygame.display.flip()

        if quitWinScreen:
            quitWinScreen = False
            return

        events = pygame.event.get()
        checkMenuEvents(events, layout)
        checkEvents(events)
        pygame.display.flip()


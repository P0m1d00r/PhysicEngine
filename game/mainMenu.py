from .menuUtils import Button, Stat, LevelMiniature, screenMiddleX, checkMenuEvents, checkMenuHover, drawMenu
from functools import partial
from .config import getScale, getMenuScale, getScreenWidth, menuScaleMultiplier
from game.levels import levels
import pygame
import sys


FONT_LEVEL_LABEL = pygame.font.SysFont('Arial', int(32 * menuScaleMultiplier * getScale() / 40))

openSettings = False
openGameSelector = False
quitGameSelector = False
startGame = False
quitGame = False
levelNumber = 0


def checkMainEvents(events: list[pygame.event.Event]):
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

def checkGameSelectorEvents(events: list[pygame.event.Event]):
    global quitGameSelector
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                quitGameSelector = True

def leaveGame():
    global quitGame
    quitGame = True

def startGameSelevtor():
    global openGameSelector
    openGameSelector = True

def startGameSettings():
    global openSettings
    openSettings = True

def startGameSelectorLevel(level: int):
    global levelNumber
    global quitGameSelector
    global startGame
    levelNumber = level
    quitGameSelector = True
    startGame = True

def mainMenu(screen: pygame.Surface, clock: pygame.time.Clock):
    global openSettings
    global openGameSelector
    global quitGame
    global levelNumber
    global quitGameSelector
    global startGame

    MAIN_LAYOUT: tuple[list[Button], list[Stat], list[LevelMiniature]] = (
        [
            Button('Start Game', int(screenMiddleX(8)), 7, 8, 1, startGameSelevtor),
            Button('Settings', int(screenMiddleX(8)), 9, 8, 1, startGameSettings),
            Button('Quit', int(screenMiddleX(8)), 11, 8, 1, leaveGame),
        ],
        [],
        []
    )

    while True:
        clock.tick(60)

        #checks if open other menu
        if quitGame:
            pygame.quit()
            sys.exit()
        elif openSettings:
            openSettings = False
            settingsMenu(screen, clock)
        elif openGameSelector:
            openGameSelector = False
            gameSelectorMenu(screen, clock)

        if startGame:
            startGame = False
            return levelNumber

        #check hover
        checkMenuHover(MAIN_LAYOUT)

        #draw menu
        screen.fill('#353540')
        drawMenu(screen, MAIN_LAYOUT)
        pygame.display.flip()

        #events etc.
        events = pygame.event.get()
        checkMainEvents(events)
        checkMenuEvents(events, MAIN_LAYOUT)



def settingsMenu(screen: pygame.Surface, clock: pygame.time.Clock):
    screen.fill((0,255,0))
    pygame.display.flip()
    while True:
        clock.tick(60)
        events = pygame.event.get()
        checkMainEvents(events)


def gameSelectorMenu(screen: pygame.Surface, clock: pygame.time.Clock):
    global quitGameSelector
    quitGameSelector = False

    GAME_SELECTION_LAYOUT: tuple[list[Button], list[Stat], list[LevelMiniature]] = (
        [],
        [],
        []
    )

    offset = getScreenWidth() / 4 / getMenuScale()

    for i in range(len(levels)):
        x = screenMiddleX(9) + (-offset if i % 2 == 0 else offset)
        y = 2 + 6 * (i // 2)
        GAME_SELECTION_LAYOUT[2].append(LevelMiniature(x, y, 9, levels[i], partial(startGameSelectorLevel, i)))

    while True:
        clock.tick(60)

        if quitGameSelector:
            quitGameSelector = False
            return

        # draw menu
        screen.fill('#353540')
        for i in range(len(GAME_SELECTION_LAYOUT[2])):
            lvl = GAME_SELECTION_LAYOUT[2][i]
            text = f'LEVEL {i + 1}'
            label = FONT_LEVEL_LABEL.render(text, True, (255, 255, 255))
            menuScale = getMenuScale()
            labelRect = label.get_rect(center=(lvl.x * menuScale + label.get_width() / 2, lvl.y * menuScale - (label.get_height() / 2)))
            screen.blit(label, labelRect)
        drawMenu(screen, GAME_SELECTION_LAYOUT)
        pygame.display.flip()

        # events
        events = pygame.event.get()
        checkMenuEvents(events, GAME_SELECTION_LAYOUT)
        checkGameSelectorEvents(events)

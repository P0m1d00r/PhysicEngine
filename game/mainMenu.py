from .menuLayouts import getMainLayout, getSettingsMenuLayout, getGameSelectorLayout
from .menuUtils import checkMenuEvents, checkMenuHover, drawMenu, screenMiddleX, screenMiddleY
from .config import getMenuScale, getFontLevelLabel, setMenuScaleMultiplier, getMenuScaleMultiplier, getFontHeading, \
    getScreenWidth, getScreenHeight
from engine.classes import WorldObject
from .levels import getCurrentPalette
import pygame
import sys

playerObj: WorldObject
openSettings = False
quitSettings = False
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

def checkSettingsEvents(events: list[pygame.event.Event]):
    global quitSettings
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                quitSettings = True

def leaveGame():
    global quitGame
    quitGame = True

def startGameSelevtor():
    global openGameSelector
    openGameSelector = True

def startGameSettings():
    global openSettings
    openSettings = True

def addMenuScaleMultiplier():
    scaleMultiplier = getMenuScaleMultiplier()
    if scaleMultiplier < 2:
        scaleMultiplier += 0.1
        scaleMultiplier = round(scaleMultiplier, 1)
    setMenuScaleMultiplier(scaleMultiplier)

def subMenuScaleMultiplier():
    scaleMultiplier = getMenuScaleMultiplier()
    if scaleMultiplier > 0.5:
        scaleMultiplier -= 0.1
        scaleMultiplier = round(scaleMultiplier, 1)
    setMenuScaleMultiplier(scaleMultiplier)

def getMenuScaleMultiplierStr():
    scale = getMenuScaleMultiplier()
    return str(scale)

def startGameSelectorLevel(level: int):
    global levelNumber
    global quitGameSelector
    global startGame
    levelNumber = level
    quitGameSelector = True
    startGame = True

def getCurrentPaletteName():
    return getCurrentPalette().name

def getPlayerRedStr():
    return str(playerObj.color[0])
def getPlayerGreenStr():
    return str(playerObj.color[1])
def getPlayerBlueStr():
    return str(playerObj.color[2])
def addPlayerRed():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[0] <= 245:
        playerObj.color = (r + 10, g, b)
    else:
        playerObj.color = (255, g, b)
def subPlayerRed():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[0] >= 10:
        playerObj.color = (r - 10, g, b)
    else:
        playerObj.color = (0, g, b)
def addPlayerGreen():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[1] <= 245:
        playerObj.color = (r, g + 10, b)
    else:
        playerObj.color = (r, 255, b)
def subPlayerGreen():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[1] >= 10:
        playerObj.color = (r, g - 10, b)
    else:
        playerObj.color= (r, 0, b)
def addPlayerBlue():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[2] <= 245:
        playerObj.color = (r, g, b + 10)
    else:
        playerObj.color = (r, g, 255)
def subPlayerBlue():
    global playerObj
    r, g, b = playerObj.color
    if playerObj.color[2] >= 10:
        playerObj.color = (r, g, b - 10)
    else:
        playerObj.color = (r, g, 0)


def mainMenu(screen: pygame.Surface, clock: pygame.time.Clock, player: WorldObject):
    global openSettings
    global openGameSelector
    global quitGame
    global levelNumber
    global quitGameSelector
    global startGame
    global playerObj
    playerObj = player

    while True:
        clock.tick(60)

        #checks if open other menu
        if quitGame:
            pygame.quit()
            sys.exit()
        elif openSettings:
            openSettings = False
            settingsMenu(screen, clock, player)
        elif openGameSelector:
            openGameSelector = False
            gameSelectorMenu(screen, clock)

        if startGame:
            startGame = False
            return levelNumber

        #check hover

        menuLayout = getMainLayout()
        checkMenuHover(menuLayout)

        #draw menu
        screen.fill('#353540')
        drawMenu(screen, menuLayout)
        headingFont = getFontHeading()
        label = headingFont.render('Physic Engine', True, '#ffffff')
        labelRect = label.get_rect(center=(getScreenWidth() / 2, (getScreenHeight() / 2) - 1 * getMenuScale() - headingFont.get_height() / 2))
        screen.blit(label, labelRect)
        pygame.display.flip()

        #events etc.
        events = pygame.event.get()
        checkSettingsEvents(events)
        checkMenuEvents(events, menuLayout)

def settingsMenu(screen: pygame.Surface, clock: pygame.time.Clock, player: WorldObject):
    global quitSettings
    quitSettings = False

    while True:
        clock.tick(60)

        if quitSettings:
            quitSettings = False
            return

        settingsLayout = getSettingsMenuLayout()

        # draw menu
        checkMenuHover(settingsLayout)
        screen.fill('#353540')
        drawMenu(screen, settingsLayout)
        labelFont = getFontLevelLabel()
        colorLabel = labelFont.render('Player Color:', True, '#ffffff')
        colorLabelRect = colorLabel.get_rect(center=((screenMiddleX(3) - 5) * getMenuScale() + colorLabel.get_width() / 2 , (screenMiddleY(1) - 5) * getMenuScale() - colorLabel.get_height() / 2))
        sizeLabel = labelFont.render('Size:', True, '#ffffff')
        sizeLabelRect = sizeLabel.get_rect(center=((screenMiddleX(3)) * getMenuScale() + sizeLabel.get_width() / 2 , (screenMiddleY(1) - 0.5) * getMenuScale() - sizeLabel.get_height() / 2))
        themeLabel = labelFont.render('Theme:', True, '#ffffff')
        themeLabelRect = themeLabel.get_rect(center=((screenMiddleX(3) - 5) * getMenuScale() + themeLabel.get_width() / 2, (screenMiddleY(1) - 0.5) * getMenuScale() - themeLabel.get_height() / 2))

        screen.blit(colorLabel, colorLabelRect)
        screen.blit(sizeLabel, sizeLabelRect)
        screen.blit(themeLabel, themeLabelRect)

        palette = getCurrentPalette()
        pygame.draw.rect(screen, palette.background, ((screenMiddleX(3) + 5) * getMenuScale(), screenMiddleY(1) * getMenuScale(), 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.draw.rect(screen, palette.floor, ((screenMiddleX(3) + 5) * getMenuScale() + 1.2 * getMenuScale(), screenMiddleY(1) * getMenuScale() , 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.draw.rect(screen, palette.walls, ((screenMiddleX(3) + 5) * getMenuScale() + 2.4 * getMenuScale(), screenMiddleY(1) * getMenuScale(), 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.draw.rect(screen, palette.jumps, ((screenMiddleX(3) + 5) * getMenuScale(), screenMiddleY(1) * getMenuScale() + 1.2 * getMenuScale(), 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.draw.rect(screen, palette.heavy, ((screenMiddleX(3) + 5) * getMenuScale() + 1.2 * getMenuScale(), screenMiddleY(1) * getMenuScale() + 1.2 * getMenuScale(), 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.draw.rect(screen, player.color, ((screenMiddleX(3) + 5) * getMenuScale() + 2.4 * getMenuScale(), screenMiddleY(1) * getMenuScale() + 1.2 * getMenuScale(), 1 * getMenuScale(), 1 * getMenuScale()))
        pygame.display.flip()

        # events
        events = pygame.event.get()
        checkSettingsEvents(events)
        checkMenuEvents(events, settingsLayout)

def gameSelectorMenu(screen: pygame.Surface, clock: pygame.time.Clock):
    global quitGameSelector
    quitGameSelector = False

    while True:
        clock.tick(60)

        if quitGameSelector:
            quitGameSelector = False
            return

        gameSelectorLayout = getGameSelectorLayout()

        # draw menu
        screen.fill('#353540')
        fontLevelLabel = getFontLevelLabel()
        for i in range(len(gameSelectorLayout[2])):
            lvl = gameSelectorLayout[2][i]
            text = f'LEVEL {i + 1}'
            label = fontLevelLabel.render(text, True, (255, 255, 255))
            menuScale = getMenuScale()
            labelRect = label.get_rect(center=(lvl.x * menuScale + label.get_width() / 2, lvl.y * menuScale - (label.get_height() / 2)))
            screen.blit(label, labelRect)
        drawMenu(screen, gameSelectorLayout)
        pygame.display.flip()

        # events
        events = pygame.event.get()
        checkMenuEvents(events, gameSelectorLayout)
        checkGameSelectorEvents(events)

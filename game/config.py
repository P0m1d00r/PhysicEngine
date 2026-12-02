import pygame
from engine.classes import WorldObject, Position, Rectangle, Circle
from pathlib import Path

pygame.font.init()

screen_width = 1920
screen_height = 1080
scale = screen_width / 48
MAP_WIDTH = 75
MAP_HEIGHT = 37.5
menuScaleMultiplier = 2
gameTime = 0

fontLevelLabel: pygame.font.Font = None
fontButton: pygame.font.Font = None
fontStat: pygame.font.Font = None
fontHeading: pygame.font.Font = None

fontsDir = Path(__file__).parent.parent / 'assets' / 'fonts'
pixelFontDir = fontsDir / 'pixel' / 'Silkscreen-Regular.ttf'
monoFontDir = fontsDir / 'mono' / 'RobotoMono-Medium.ttf'

def getScreenWidth():
    return screen_width
def setScreenWidth(value: int):
    global screen_width
    global scale
    screen_width = value
    scale = value / 48
    reloadFonts()
    from .menuLayouts import (reloadLayouts)
    reloadLayouts()
def getScreenHeight():
    return screen_height
def setScreenHeight(value: int):
    global screen_height
    screen_height = value
def getMenuScaleMultiplier():
    return menuScaleMultiplier
def setMenuScaleMultiplier(value: int):
    global menuScaleMultiplier
    menuScaleMultiplier = value
    reloadFonts()
    from .menuLayouts import (reloadLayouts)
    reloadLayouts()
def getMenuScale():
    return menuScaleMultiplier * scale
def getScale():
    return scale

def getMapHeight():
    return MAP_HEIGHT * scale
def getMapWidth():
    return MAP_WIDTH * scale
def getGameTime():
    return gameTime
def setGameTime(value: int):
    global gameTime
    gameTime = value


def getFontLevelLabel():
    return fontLevelLabel
def getFontButton():
    return fontButton
def getFontStat():
    return fontStat
def getFontHeading():
    return fontHeading
def reloadFonts():
    global fontLevelLabel, fontButton, fontStat, fontHeading
    fontLevelLabel = pygame.font.Font(pixelFontDir, int(32 * menuScaleMultiplier * scale / 40))
    fontButton = pygame.font.Font(monoFontDir, int(24 * menuScaleMultiplier * scale / 40))
    fontStat = pygame.font.Font(monoFontDir, int(18 * menuScaleMultiplier * scale / 40))
    fontHeading = pygame.font.Font(pixelFontDir, int(96 * menuScaleMultiplier * scale / 40))

reloadFonts()

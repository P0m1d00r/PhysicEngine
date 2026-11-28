from engine.classes import WorldObject
from .config import SCALE, SCREEN_WIDTH, SCREEN_HEIGHT, MENU_SCALE
import pygame
from .menuUtils import Button, Stat, LevelMiniature, screenMiddleX, checkMenuEvents, checkMenuHover, drawMenu
import sys
from engine.classes import Rectangle, Circle, WorldObject, Position

pygame.font.init()

menuActions = []

global playerObj

leftMenu = False

def closeMenu():
    global leftMenu
    leftMenu = True

def restartGame():
    menuActions.append('RESTART')
    closeMenu()

def openMainMenu():
    menuActions.append('OPEN_MAIN_MENU')
    closeMenu()

def addPlayerMass():
    global playerObj
    playerObj.mass += 1

def subPlayerMass():
    global playerObj
    if playerObj.mass > 1:
        playerObj.mass -= 1

def addPlayerRestitution():
    global playerObj
    playerObj.restitution += 0.1
    playerObj.restitution = round(playerObj.restitution, 1)

def subPlayerRestitution():
    global playerObj
    if playerObj.restitution >= 0.1:
        playerObj.restitution -= 0.1
        playerObj.restitution = round(playerObj.restitution, 1)

def switchPlayerMesh():
    global playerObj
    if playerObj.mesh.type == 'rectangle':
        playerObj.mesh = Circle(radius=0.5)
    else:
        playerObj.mesh = Rectangle(width=1, height=1)

def getMass() -> str:
    global playerObj
    return str(playerObj.mass)

def getRestitution() -> str:
    global playerObj
    return str(playerObj.restitution)

def getPlayerMesh() -> str:
    global playerObj
    if playerObj.mesh.type == 'rectangle':
        return 'rect'
    else:
        return 'circle'

def checkEvents(events: list[pygame.event.Event]):
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                closeMenu()


def openGameMenu(screen: pygame.Surface, player: WorldObject, clock: pygame.time.Clock):
    global menuActions
    global leftMenu
    global playerObj
    leftMenu = False
    playerObj = player
    menuActions = []

    # [0] -> Buttons, [1] -> Stats
    MENU_LAYOUT: tuple[list[Button], list[Stat], list[LevelMiniature]] = (
        [
            Button('Continue', int(screenMiddleX(8)), 8, 8, 1, closeMenu),
            Button('Restart', int(screenMiddleX(8)), 10, 8, 1, restartGame),
            Button('Quit', int(screenMiddleX(8)), 12, 8, 1, openMainMenu)
        ],
        [
            Stat('Mass', getMass, int(screenMiddleX(3) - 5), 2, addPlayerMass, subPlayerMass),
            Stat('Restitution', getRestitution, int(screenMiddleX(3)), 2, addPlayerRestitution, subPlayerRestitution),
            Stat('Mesh', getPlayerMesh, int(screenMiddleX(3) + 5), 2, switchPlayerMesh, switchPlayerMesh),
        ],
        []
    )

    while True:
        clock.tick(60)

        if leftMenu:
            leftMenu = False
            return menuActions

        # check hover
        checkMenuHover(MENU_LAYOUT)

        # screen etc.
        screen.fill('#353540')

        drawMenu(screen, MENU_LAYOUT)
        pygame.display.flip()

        # actions etc.
        events = pygame.event.get()
        checkMenuEvents(events, MENU_LAYOUT)
        checkEvents(events)

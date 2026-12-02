from engine.world import World
from engine.classes import WorldObject, Circle, Rectangle, Position
from engine.collisions import getRectangleCorners, checkColision
from game.config import getMapWidth, getMapHeight, getScale, fontLevelLabel, getGameTime, setGameTime, getScreenWidth, getScreenHeight, setScreenWidth, setScreenHeight, setMenuScaleMultiplier
from game.gameMenu import openGameMenu
from game.levels import getLevels, getCurrentPaletteColor
from game.mainMenu import mainMenu
from game.winScreen import showWinScreen

import pygame
import threading
import sys
import copy

jumpingCooldown: int = 0
activateMenu = False
menuActions = []

level = 0
world = World(gravity=9.81)
player = WorldObject(mass=1, position=Position(1, 4.5), mesh=Circle(radius=0.5), rotation=0, restitution=0.5, color=(180,80,80))
finish = WorldObject(mass=0, position=Position(3, 10), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(0, 255, 0))

levelsNumber = len(getLevels())

def drawObject(object: WorldObject, screen: pygame.Surface):
    screenWidth = getScreenWidth()
    screenHeight = getScreenHeight()
    scale = getScale()
    mapWidth = getMapWidth()
    mapHeight = getMapHeight()
    cameraX = min(max(player.position.x * scale - screenWidth / 2, 0), mapWidth - screenWidth)
    cameraY = min(max(player.position.y * scale - screenHeight / 2, 0), mapHeight - screenHeight)

    if object.mesh.type == 'rectangle':
        corners = getRectangleCorners(object)
        corners = [corners[0], corners[2], corners[3], corners[1]]
        for i in range(len(corners)):
            corners[i].x = corners[i].x * scale - cameraX
            corners[i].y = screenHeight - (corners[i].y * scale - cameraY)
        pygame.draw.polygon(screen, object.color, [(c.x, c.y) for c in corners])
    elif object.mesh.type == 'circle':
        position = (object.position.x * scale - cameraX, screenHeight - (object.position.y * scale - cameraY))
        radius = object.mesh.radius * scale
        pygame.draw.circle(screen, object.color, position, radius)

def generateFrame(screen: pygame.Surface, world: World):
    background = getCurrentPaletteColor('background')
    screen.fill(background)
    for object in world.objects:
        drawObject(object, screen)
    time = getGameTime()
    parsedTime = f'{str(time // 1000 // 60)}:{str(time // 1000 - time // 1000 // 60 * 60).zfill(2)}:{str(time - time // 1000 * 1000).zfill(3)}'
    label = fontLevelLabel.render(parsedTime, False , (255,255,255), (0,0,0))
    labelRect = label.get_rect(center=(getScreenWidth() - label.get_width() / 2, 0 + label.get_height() / 2))
    screen.blit(label, labelRect)
    pygame.display.flip()

def openMainMenu(screen: pygame.Surface, clock: pygame.time.Clock):
    global level
    level = mainMenu(screen, clock, player)
    buildLevel(level)

def checkEvents(events: list[pygame.event.Event] ,player: WorldObject):
    global jumpingCooldown
    global activateMenu

    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and jumpingCooldown <= 0:
                jumpingCooldown = 1000
                player.addForce(0, 400)
            if event.key == pygame.K_ESCAPE:
                activateMenu = True

    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
        player.addForce(2, 0)
    if keys[pygame.K_a]:
        player.addForce(-2, 0)

def buildLevel(level: int):
    global world
    global player
    global finish
    levels = getLevels()

    color = player.color
    player = WorldObject(mass=1, position=Position(1, 4.5), mesh=Circle(radius=0.5), rotation=0, restitution=0.5, color=color)
    finish = copy.deepcopy(levels[level][1])

    world.objects = []

    world.objects = copy.deepcopy(levels[level][0])
    world.objects.append(player)
    world.objects.append(finish)

def game(screen: pygame.Surface, clock: pygame.time.Clock):
    # config and settings
    global activateMenu
    global world
    global player
    global level
    global menuActions
    global levelsNumber
    global jumpingCooldown

    buildLevel(level)

    # event loop
    while True:
        time = clock.tick(60)
        jumpingCooldown -= time
        gameTime = getGameTime()
        setGameTime(gameTime + time)

        # actions
        events = pygame.event.get()
        checkEvents(events, player)

        for action in menuActions:
            if action == 'RESTART':
                buildLevel(level)
            if action == 'OPEN_MAIN_MENU':
                openMainMenu(screen, clock)

        menuActions = []

        # opening menu/ frame generation
        if activateMenu:
            activateMenu = False
            menuActions = openGameMenu(screen, player, clock)
            continue
        else:
            generateFrame(screen, world)

        # updateing objecs state
        world.update(time / 1000)
        # win condition
        if checkColision(player, finish):
            showWinScreen(screen, clock, level)
            setGameTime(0)
            level += 1
            if level < levelsNumber:
                buildLevel(level)
            else:
                level = 0
                buildLevel(level)
if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    w, h = screen.get_size()
    setScreenWidth(w)
    setScreenHeight(h)
    setMenuScaleMultiplier(2)
    clock = pygame.time.Clock()
    openMainMenu(screen, clock)
    game(screen, clock)
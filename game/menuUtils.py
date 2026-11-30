from .config import getMenuScale, getScreenWidth, MAP_WIDTH, MAP_HEIGHT, getFontButton, getFontStat, getScreenHeight
from collections.abc import Callable
from engine.classes import WorldObject
from engine.collisions import getRectangleCorners
import pygame
from typing import Literal

from .levels import getCurrentPaletteColor

pygame.font.init()


def screenMiddleX(width: float):
    screenWidth = getScreenWidth()
    return (screenWidth / 2 / getMenuScale()) - (width / 2)

def screenMiddleY(height: float):
    screenHeight = getScreenHeight()
    return (screenHeight / 2 / getMenuScale()) - (height / 2)

class Button:
    def __init__(self, text: str, x: int, y: int, width: int, height: int, action: Callable[[], None]):
        self.text = text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.isHovered = False
        self.color = '#918d8d'
        self.action = action

    def draw(self, screen: pygame.Surface):
        fontButton = getFontButton()
        if self.isHovered:
            x = self.x * getMenuScale()
            y = self.y * getMenuScale()
            width = self.width * getMenuScale()
            height = self.height * getMenuScale()

            pygame.draw.rect(screen, self.color, (x + 5, y - 5, width, height))

            pygame.draw.rect(screen, '#e39347', (x, y, width, height))
            label = fontButton.render(self.text, True, (255, 255, 255))
            labelRect = label.get_rect(center=(x + width / 2, y + height / 2))
            screen.blit(label, labelRect)
        else:
            x = self.x * getMenuScale()
            y = self.y * getMenuScale()
            width = self.width * getMenuScale()
            height = self.height * getMenuScale()

            pygame.draw.rect(screen, '#e39347', (x + 5, y - 5, width, height))

            pygame.draw.rect(screen, self.color, (x, y, width, height))
            label = fontButton.render(self.text, True, (255, 255, 255))
            labelRect = label.get_rect(center=(x + width / 2, y + height / 2))
            screen.blit(label, labelRect)

class Stat:
    def __init__(self, text: str, getValue: Callable[[], str], x: int, y: int, upArrowAction: Callable[[], None], downArrowAction: Callable[[], None]):
        self.text = text
        self.getValue = getValue
        self.x = x
        self.y = y
        self.height = 1.5
        self.width = 3
        self.arrowHeight = 0.5
        self.arrowWidth = 0.5
        self.upArrowX = self.x + self.width * 1.1
        self.upArrowY = self.y
        self.downArrowX = self.x + self.width * 1.1
        self.downArrowY = self.y + self.height - self.arrowHeight
        self.upArrowAction = upArrowAction
        self.downArrowAction = downArrowAction
        self.upArrowIsHovered = False
        self.downArrowIsHovered = False

    def draw(self, screen: pygame.Surface):
        x = self.x * getMenuScale()
        y = self.y * getMenuScale()
        width = self.width * getMenuScale()
        height = self.height * getMenuScale()
        arrowHeight = self.arrowHeight * getMenuScale()
        arrowWidth = self.arrowWidth * getMenuScale()
        upArrowX = x + width * 1.1
        upArrowY = y
        downArrowX = x + width * 1.1
        downArrowY = y + height - arrowHeight

        fontButton = getFontButton()
        fontStat = getFontStat()

        value = self.getValue()
        pygame.draw.rect(screen, '#555565', (x, y, width, height))
        label = fontButton.render(value, True, '#ffffff')
        labelRect = label.get_rect(center=(x + width / 2, y + height / 2))
        screen.blit(label, labelRect)

        pygame.draw.rect(screen, '#e39347', (x, y + height, width, height / 2))
        label = fontStat.render(self.text, True, '#ffffff')
        labelRect = label.get_rect(center=(x + width / 2, (y + height) + height / 4))
        screen.blit(label, labelRect)

        upArrowColor = '#e39347' if self.upArrowIsHovered else '#555565'
        downArrowColor = '#e39347' if self.downArrowIsHovered else '#555565'

        pygame.draw.polygon(screen, upArrowColor, [
            (upArrowX + arrowWidth / 2, upArrowY),
            (upArrowX, upArrowY + arrowHeight),
            (upArrowX + arrowWidth, upArrowY + arrowHeight),
        ])
        pygame.draw.polygon(screen, downArrowColor, [
            (downArrowX, downArrowY),
            (downArrowX + arrowWidth, downArrowY),
            (downArrowX + arrowWidth / 2, downArrowY + arrowHeight),
        ])

class LevelMiniature:
    def __init__(self, x: int, y: int, width: int, level: tuple[list[WorldObject], WorldObject], action: Callable[[], None]):
        self.x = x
        self.y = y
        self.level = level
        self.action = action
        self.width = width
        self.height = (width * MAP_HEIGHT) / MAP_WIDTH
        self.blockScale = self.width / MAP_WIDTH

    def getObjects(self):
        objects = []
        objects.extend(self.level[0])
        objects.append(self.level[1])

        x = self.x * getMenuScale()
        y = self.y * getMenuScale()
        width = self.width * getMenuScale()
        height = self.height * getMenuScale()
        blockScale = self.blockScale * getMenuScale()

        finaleObjects: list[tuple[Literal['rectangle'], str, list[tuple[float, float]]] | tuple[Literal['circle'], str, tuple[float, float], float]] = []
        for obj in objects:
            if obj.mesh.type == 'rectangle':
                corners = getRectangleCorners(obj)
                corners = [corners[0], corners[2], corners[3], corners[1]]
                for i in range(len(corners)):
                    corners[i].x = x + (corners[i].x * blockScale)
                    corners[i].y = y + (height - (corners[i].y * blockScale))
                finalCorners = [(c.x, c.y) for c in corners]
                finaleObjects.append(('rectangle', obj.color, finalCorners))
            elif obj.mesh.type == 'circle':
                position: tuple[float, float] = (x + (obj.position.x * blockScale) , y + (height - (obj.position.y * blockScale)))
                radius: float = obj.mesh.radius * blockScale
                finaleObjects.append(('circle', obj.color, position, radius))
        return finaleObjects

    def draw(self, screen: pygame.Surface):
        x = self.x * getMenuScale()
        y = self.y * getMenuScale()
        width = self.width * getMenuScale()
        height = self.height * getMenuScale()

        objects = self.getObjects()

        background = getCurrentPaletteColor('background')
        pygame.draw.rect(screen, background, (x, y, width, height))
        for obj in objects:
            if obj[0] == 'rectangle':
                pygame.draw.polygon(screen, obj[1], obj[2])
            elif obj[0] == 'circle':
                pygame.draw.circle(screen, obj[1], obj[2], obj[3])



def drawMenu(screen: pygame.Surface, menuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]]):
    for button in menuLayout[0]:
        button.draw(screen)
    for stat in menuLayout[1]:
        stat.draw(screen)
    for lvl in menuLayout[2]:
        lvl.draw(screen)

def checkMenuEvents(events: list[pygame.event.Event],menuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]]):
    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == pygame.BUTTON_LEFT:
                mouseX, mouseY = event.pos
                for button in menuLayout[0]:
                    x = button.x * getMenuScale()
                    y = button.y * getMenuScale()
                    width = button.width * getMenuScale()
                    height = button.height * getMenuScale()

                    if x < mouseX < (x + width) and y < mouseY < (y + height):
                        button.action()
                for stat in menuLayout[1]:
                    x = stat.x * getMenuScale()
                    y = stat.y * getMenuScale()
                    width = stat.width * getMenuScale()
                    height = stat.height * getMenuScale()
                    arrowHeight = stat.arrowHeight * getMenuScale()
                    arrowWidth = stat.arrowWidth * getMenuScale()
                    upArrowX = x + width * 1.1
                    upArrowY = y
                    downArrowX = x + width * 1.1
                    downArrowY = y + height - arrowHeight

                    if upArrowX < mouseX < (upArrowX + arrowWidth ) and upArrowY < mouseY < (upArrowY + arrowHeight):
                        stat.upArrowAction()
                    if downArrowX < mouseX < (downArrowX + arrowWidth ) and downArrowY < mouseY < (downArrowY + arrowHeight):
                        stat.downArrowAction()
                for lvl in menuLayout[2]:
                    x = lvl.x * getMenuScale()
                    y = lvl.y * getMenuScale()
                    width = lvl.width * getMenuScale()
                    height = lvl.height * getMenuScale()

                    if x < mouseX < (x + width ) and y < mouseY < (y + height ):
                        lvl.action()

def checkMenuHover(menuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]]):
    buttons = menuLayout[0]
    mouseX, mouseY = pygame.mouse.get_pos()
    for button in buttons:
        x = button.x * getMenuScale()
        y = button.y * getMenuScale()
        width = button.width * getMenuScale()
        height = button.height * getMenuScale()

        if x < mouseX < (x + width) and y < mouseY < (y + height):
            button.isHovered = True
        else:
            button.isHovered = False
    stats = menuLayout[1]
    for stat in stats:
        x = stat.x * getMenuScale()
        y = stat.y * getMenuScale()
        width = stat.width * getMenuScale()
        height = stat.height * getMenuScale()
        arrowHeight = stat.arrowHeight * getMenuScale()
        arrowWidth = stat.arrowWidth * getMenuScale()
        upArrowX = x + width * 1.1
        upArrowY = y
        downArrowX = x + width * 1.1
        downArrowY = y + height - arrowHeight

        if upArrowX < mouseX < (upArrowX + arrowWidth) and upArrowY < mouseY < (upArrowY + arrowHeight):
            stat.upArrowIsHovered = True
        else:
            stat.upArrowIsHovered = False
        if downArrowX < mouseX < (downArrowX + arrowWidth) and downArrowY < mouseY < (downArrowY + arrowHeight):
            stat.downArrowIsHovered = True
        else:
            stat.downArrowIsHovered = False
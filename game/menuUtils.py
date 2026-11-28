from .config import MENU_SCALE, SCALE, SCREEN_WIDTH, SCREEN_HEIGHT, MAP_HEIGHT, MAP_WIDTH
from collections.abc import Callable
from engine.classes import WorldObject, Position
from engine.collisions import getRectangleCorners
import pygame
from typing import Literal

pygame.font.init()

FONT_BUTTON = pygame.font.SysFont('Arial', int(36 * MENU_SCALE / SCALE))
FONT_STAT = pygame.font.SysFont('Arial', int(18 * MENU_SCALE / SCALE))

def screenMiddleX(width: int):
    return (SCREEN_WIDTH / 2 / MENU_SCALE) - (width / 2)

class Button:
    def __init__(self, text: str, x: int, y: int, width: int, height: int, action: Callable[[], None]):
        self.text = text
        self.x = x * MENU_SCALE
        self.y = y * MENU_SCALE
        self.width = width * MENU_SCALE
        self.height = height * MENU_SCALE
        self.isHovered = False
        self.color = '#918d8d'
        self.action = action

    def draw(self, screen: pygame.Surface):
        if self.isHovered:
            pygame.draw.rect(screen, self.color, (self.x + 5, self.y - 5, self.width, self.height))

            pygame.draw.rect(screen, '#e39347', (self.x, self.y, self.width, self.height))
            label = FONT_BUTTON.render(self.text, True, (255, 255, 255))
            labelRect = label.get_rect(center=(self.x + self.width / 2, self.y + self.height / 2))
            screen.blit(label, labelRect)
        else:
            pygame.draw.rect(screen, '#e39347', (self.x + 5, self.y - 5, self.width, self.height))

            pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
            label = FONT_BUTTON.render(self.text, True, (255, 255, 255))
            labelRect = label.get_rect(center=(self.x + self.width / 2, self.y + self.height / 2))
            screen.blit(label, labelRect)

class Stat:
    def __init__(self, text: str, getValue: Callable[[], str], x: int, y: int, upArrowAction: Callable[[], None], downArrowAction: Callable[[], None]):
        self.text = text
        self.getValue = getValue
        self.x = x * MENU_SCALE
        self.y = y * MENU_SCALE
        self.height = 1.5 * MENU_SCALE
        self.width = 3 * MENU_SCALE
        self.arrowHeight = 0.5 * MENU_SCALE
        self.arrowWidth = 0.5 * MENU_SCALE
        self.upArrowX = self.x + self.width * 1.1
        self.upArrowY = self.y
        self.downArrowX = self.x + self.width * 1.1
        self.downArrowY = self.y + self.height - self.arrowHeight
        self.upArrowAction = upArrowAction
        self.downArrowAction = downArrowAction
        self.upArrowIsHovered = False
        self.downArrowIsHovered = False

    def draw(self, screen: pygame.Surface):
        value = self.getValue()
        pygame.draw.rect(screen, '#555565', (self.x, self.y, self.width, self.height))
        label = FONT_BUTTON.render(value, True, '#ffffff')
        labelRect = label.get_rect(center=(self.x + self.width / 2, self.y + self.height / 2))
        screen.blit(label, labelRect)

        pygame.draw.rect(screen, '#e39347', (self.x, self.y + self.height, self.width, self.height / 2))
        label = FONT_STAT.render(self.text, True, '#ffffff')
        labelRect = label.get_rect(center=(self.x + self.width / 2, (self.y + self.height) + self.height / 4))
        screen.blit(label, labelRect)

        upArrowColor = '#e39347' if self.upArrowIsHovered else '#555565'
        downArrowColor = '#e39347' if self.downArrowIsHovered else '#555565'

        pygame.draw.polygon(screen, upArrowColor, [
            (self.upArrowX + self.arrowWidth / 2, self.upArrowY),
            (self.upArrowX, self.upArrowY + self.arrowHeight),
            (self.upArrowX + self.arrowWidth, self.upArrowY + self.arrowHeight),
        ])
        pygame.draw.polygon(screen, downArrowColor, [
            (self.downArrowX, self.downArrowY),
            (self.downArrowX + self.arrowWidth, self.downArrowY),
            (self.downArrowX + self.arrowWidth / 2, self.downArrowY + self.arrowHeight),
        ])

class LevelMiniature:
    def __init__(self, x: int, y: int, width: int, level: tuple[list[WorldObject], WorldObject], action: Callable[[], None]):
        self.x = x * MENU_SCALE
        self.y = y * MENU_SCALE
        self.level = level
        self.action = action
        self.width = width * MENU_SCALE
        self.height = (width * MENU_SCALE * MAP_HEIGHT) / MAP_WIDTH
        self.blockScale = (SCALE * self.width) / MAP_WIDTH
        self.objects = self.getObjects()

    def getObjects(self):
        objects = []
        objects.extend(self.level[0])
        objects.append(self.level[1])

        finaleObjects: list[tuple[Literal['rectangle'], str, list[tuple[float, float]]] | tuple[Literal['circle'], str, tuple[float, float], float]] = []
        for obj in objects:
            if obj.mesh.type == 'rectangle':
                corners = getRectangleCorners(obj)
                corners = [corners[0], corners[2], corners[3], corners[1]]
                for i in range(len(corners)):
                    corners[i].x = self.x + (corners[i].x * self.blockScale)
                    corners[i].y = self.y + (self.height - (corners[i].y * self.blockScale))
                finalCorners = [(c.x, c.y) for c in corners]
                finaleObjects.append(('rectangle', obj.color, finalCorners))
            elif obj.mesh.type == 'circle':
                position: tuple[float, float] = (self.x + (obj.position.x * self.blockScale) , self.y + (self.height - (obj.position.y * self.blockScale)))
                radius: float = obj.mesh.radius * self.blockScale
                finaleObjects.append(('circle', obj.color, position, radius))
        return finaleObjects

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, '#dddddd', (self.x, self.y, self.width, self.height))
        for obj in self.objects:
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
                    if button.x < mouseX < (button.x + button.width) and button.y < mouseY < (button.y + button.height):
                        button.action()
                for stat in menuLayout[1]:
                    if stat.upArrowX < mouseX < (stat.upArrowX + stat.arrowWidth ) and stat.upArrowY < mouseY < (stat.upArrowY + stat.arrowHeight):
                        stat.upArrowAction()
                    if stat.downArrowX < mouseX < (stat.downArrowX + stat.arrowWidth ) and stat.downArrowY < mouseY < (stat.downArrowY + stat.arrowHeight):
                        stat.downArrowAction()
                for lvl in menuLayout[2]:
                    if lvl.x < mouseX < (lvl.x + lvl.width ) and lvl.y < mouseY < (lvl.y + lvl.height ):
                        lvl.action()

def checkMenuHover(menuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]]):
    buttons = menuLayout[0]
    mouseX, mouseY = pygame.mouse.get_pos()
    for buttonIndex in range(len(buttons)):
        if buttons[buttonIndex].x < mouseX < (buttons[buttonIndex].x + buttons[buttonIndex].width) and buttons[
            buttonIndex].y < mouseY < (buttons[buttonIndex].y + buttons[buttonIndex].height):
            buttons[buttonIndex].isHovered = True
        else:
            buttons[buttonIndex].isHovered = False
    stats = menuLayout[1]
    for stat in stats:
        if stat.upArrowX < mouseX < (stat.upArrowX + stat.arrowWidth) and stat.upArrowY < mouseY < (stat.upArrowY + stat.arrowHeight):
            stat.upArrowIsHovered = True
        else:
            stat.upArrowIsHovered = False
        if stat.downArrowX < mouseX < (stat.downArrowX + stat.arrowWidth) and stat.downArrowY < mouseY < (stat.downArrowY + stat.arrowHeight):
            stat.downArrowIsHovered = True
        else:
            stat.downArrowIsHovered = False
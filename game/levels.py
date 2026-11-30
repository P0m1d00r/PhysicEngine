from collections.abc import Callable

from engine.classes import WorldObject, Rectangle, Circle, Position
from dataclasses import dataclass
from typing import Literal
from functools import partial

currentPalette = 0

@dataclass
class colorPalette:
    name: str
    floor: tuple[int, int, int]
    walls: tuple[int, int, int]
    jumps: tuple[int, int, int]
    heavy: tuple[int, int, int]
    background: tuple[int, int, int]

palettes: list[colorPalette] = []
palettes.append(colorPalette(name='default', floor=(77, 63, 56), walls=(189, 170, 151), jumps=(139, 145, 80), heavy=(136, 136, 221), background=(100, 100, 100)))
palettes.append(colorPalette(name='ocean', floor=(28, 52, 74), walls=(120, 170, 200), jumps=(90, 220, 190), heavy=(240, 160, 80), background=(210, 235, 245)))
palettes.append(colorPalette(name='forest', floor=(52, 40, 30), walls=(96, 130, 80), jumps=(200, 220, 90), heavy=(170, 110, 70), background=(175, 205, 220)))
palettes.append(colorPalette(name='sunset', floor=(70, 35, 50), walls=(240, 150, 110), jumps=(255, 210, 90), heavy=(150, 90, 170), background=(36, 20, 46)))
palettes.append(colorPalette(name='neon', floor=(20, 20, 30), walls=(70, 70, 110), jumps=(255, 0, 170), heavy=(0, 200, 255), background=(8, 6, 16)))
palettes.append(colorPalette(name='mono', floor=(35, 35, 35), walls=(170, 170, 170), jumps=(235, 235, 235), heavy=(100, 100, 100), background=(15, 15, 15)))
palettes.append(colorPalette(name='candy', floor=(110, 70, 110), walls=(250, 200, 220), jumps=(160, 230, 210), heavy=(180, 160, 250), background=(255, 245, 225)))
palettes.append(colorPalette(name='lava', floor=(40, 20, 20), walls=(110, 60, 50), jumps=(255, 140, 0), heavy=(200, 40, 40), background=(18, 8, 8)))

def getCurrentPalette():
    return palettes[currentPalette]

def getCurrentPaletteColor(type: Literal['floor', 'walls', 'jumps', 'heavy', 'background']) -> tuple[int, int, int]:
    if type == 'floor':
        return palettes[currentPalette].floor
    elif type == 'walls':
        return palettes[currentPalette].walls
    elif type == 'jumps':
        return palettes[currentPalette].jumps
    elif type == 'heavy':
        return palettes[currentPalette].heavy
    elif type == 'background':
        return palettes[currentPalette].background
    else:
        return (0,0,0)

def nextPalette():
    global currentPalette
    if currentPalette < len(palettes) - 1:
        currentPalette += 1
    else:
        currentPalette = 0
    from .menuLayouts import (reloadLayouts)
    reloadLayouts()

def previousPalette():
    global currentPalette
    if currentPalette > 0:
        currentPalette -= 1
    else:
        currentPalette = len(palettes) - 1
    from .menuLayouts import (reloadLayouts)
    reloadLayouts()

levels: list[tuple[list[tuple[WorldObject, Callable[[], tuple[int, int, int]]]], tuple[WorldObject, Callable[[], tuple[int, int, int]]]]] = [
    (
        [
            # floor
            (WorldObject(mass=0, position=Position(30.5, 1.75), mesh=Rectangle(width=61, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(71, 1.75), mesh=Rectangle(width=8, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(37.5, 0.25), mesh=Rectangle(width=75, height=0.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),

            # jumps
            (WorldObject(mass=0, position=Position(6, 3.5), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(8, 4), mesh=Rectangle(width=1, height=2), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(10, 4.5), mesh=Rectangle(width=1, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(12, 5), mesh=Rectangle(width=1, height=4), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(14, 5.5), mesh=Rectangle(width=1, height=5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(16, 6), mesh=Rectangle(width=1, height=6), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(18, 6.5), mesh=Rectangle(width=1, height=7), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(20, 7), mesh=Rectangle(width=1, height=8), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(22, 7.5), mesh=Rectangle(width=1, height=9), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(24, 8), mesh=Rectangle(width=1, height=10), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # green jumps
            (WorldObject(mass=0, position=Position(27, 3.5), mesh=Rectangle(width=5, height=1), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(30, 8), mesh=Rectangle(width=1, height=10), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(32, 3.5), mesh=Rectangle(width=3, height=1), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(33, 10.5), mesh=Rectangle(width=1, height=11), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # stairs
            (WorldObject(mass=20, position=Position(36, 3.75), mesh=Rectangle(width=1.5, height=1.5), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),
            (WorldObject(mass=0, position=Position(43.5, 4.5), mesh=Rectangle(width=1.5, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(45, 5.25), mesh=Rectangle(width=1.5, height=4.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(46.5, 6), mesh=Rectangle(width=1.5, height=6), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # floor square
            (WorldObject(mass=30, position=Position(52, 4), mesh=Rectangle(width=4.5, height=2), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # wall
            (WorldObject(mass=0, position=Position(74.5, 20.25), mesh=Rectangle(width=1, height=34.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            (WorldObject(mass=0, position=Position(73, 4.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(71, 6.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 8.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(71, 10.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 12.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),

            # 2nd floor
            (WorldObject(mass=0, position=Position(22, 16.5), mesh=Rectangle(width=44, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(59, 16.5), mesh=Rectangle(width=22, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # small wall
            (WorldObject(mass=0, position=Position(61.5, 18.5), mesh=Rectangle(width=1, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=20, position=Position(65.75, 17.75), mesh=Rectangle(width=1.5, height=1.5), rotation=0, restitution=1, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # hole
            (WorldObject(mass=0, position=Position(46, 13.75), mesh=Rectangle(width=6, height=0.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(43.5, 15), mesh=Rectangle(width=1, height=2), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(48.5, 15), mesh=Rectangle(width=1, height=2), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=30, position=Position(56.5, 18.5), mesh=Rectangle(width=3, height=3), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # stairs
            (WorldObject(mass=0, position=Position(20, 17.75), mesh=Rectangle(width=1, height=1.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(18, 18.5), mesh=Rectangle(width=1, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(16, 19.25), mesh=Rectangle(width=1, height=4.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(7, 20), mesh=Rectangle(width=14, height=6), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

        ],

        (WorldObject(mass=0, position=Position(3, 23.5), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(0, 255, 0)), lambda: (0, 255, 0)),
    ),
    (
        [
            # floor
            (WorldObject(mass=0, position=Position(10, 1.75), mesh=Rectangle(width=20, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(51, 1.75), mesh=Rectangle(width=48, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(37.5, 0.25), mesh=Rectangle(width=75, height=0.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),

            # boxes
            (WorldObject(mass=30, position=Position(9, 4.25), mesh=Rectangle(width=4, height=2.5), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),
            (WorldObject(mass=30, position=Position(14.25, 4.25), mesh=Rectangle(width=2.5, height=2.5), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # stairs + bounces
            (WorldObject(mass=0, position=Position(30, 3.75), mesh=Rectangle(width=1, height=1.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(32, 4.5), mesh=Rectangle(width=1, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(34, 5.25), mesh=Rectangle(width=1, height=4.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(36, 6), mesh=Rectangle(width=1, height=6), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(38, 6.75), mesh=Rectangle(width=1, height=7.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(40, 7.5), mesh=Rectangle(width=1, height=9), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(43.5, 3.25), mesh=Rectangle(width=5, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(47, 7.25), mesh=Rectangle(width=1, height=8.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(50.5, 3.25), mesh=Rectangle(width=5, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(54, 7), mesh=Rectangle(width=1, height=8), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # ladder to floor 2
            #WorldObject(mass=0, position=Position(74.5, 20.25), mesh=Rectangle(width=1, height=34.5), rotation=0, restitution=0, color=(189, 170, 151)),
            (WorldObject(mass=0, position=Position(73, 4.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69.5, 6.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 8.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69.5, 10.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 12.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69.5, 14.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),

            # 2nd floor
            (WorldObject(mass=0, position=Position(16, 15.5), mesh=Rectangle(width=32, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(39.5, 15.5), mesh=Rectangle(width=9, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(51.5, 15.5), mesh=Rectangle(width=9, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(63.5, 15.5), mesh=Rectangle(width=9, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(45.5, 28), mesh=Rectangle(width=7, height=19), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # finish
            (WorldObject(mass=20, position=Position(20, 16.75), mesh=Rectangle(width=1.5, height=1.5), rotation=0, restitution=1, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),
            (WorldObject(mass=0, position=Position(6, 17.5), mesh=Rectangle(width=12, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
        ],

        (WorldObject(mass=0, position=Position(3, 19.5), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(0, 255, 0)), lambda: (0, 255, 0)),
    ),
    (
        [
            # floor
            (WorldObject(mass=0, position=Position(20, 1.75), mesh=Rectangle(width=40, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(68.5, 1.75), mesh=Rectangle(width=13, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(37.5, 0.25), mesh=Rectangle(width=75, height=0.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),

            # stairs
            (WorldObject(mass=0, position=Position(5, 3.75), mesh=Rectangle(width=1, height=1.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(7, 4.5), mesh=Rectangle(width=1, height=3), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(9, 5.25), mesh=Rectangle(width=1, height=4.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(11, 6), mesh=Rectangle(width=1, height=6), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(13, 6.75), mesh=Rectangle(width=1, height=7.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(27, 11.5), mesh=Rectangle(width=26, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(15.5, 7), mesh=Rectangle(width=1, height=8), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # box
            (WorldObject(mass=30, position=Position(25, 12.75), mesh=Rectangle(width=3, height=1.5), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # ladder
            (WorldObject(mass=0, position=Position(74.5, 20.25), mesh=Rectangle(width=1, height=34.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(69, 4.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 5.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 7.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 8.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 10.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 11.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 13.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 14.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 16.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 17.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 19.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 20.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 22.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(73, 23.75), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(69, 25.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),

            # top floor
            (WorldObject(mass=0, position=Position(27.5, 25.5), mesh=Rectangle(width=15, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(44, 25.5), mesh=Rectangle(width=12, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(60.5, 25.5), mesh=Rectangle(width=15, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # platforms
            (WorldObject(mass=0, position=Position(16, 26.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(11, 27.25), mesh=Rectangle(width=2, height=0.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(3.5, 28), mesh=Rectangle(width=7, height=1), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
        ],

        (WorldObject(mass=0, position=Position(3, 29), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(0, 255, 0)), lambda: (0, 255, 0)),
    ),
    (
        [
            # floor
            (WorldObject(mass=0, position=Position(29, 1.75), mesh=Rectangle(width=58, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(69, 1.75), mesh=Rectangle(width=12, height=2.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),
            (WorldObject(mass=0, position=Position(37.5, 0.25), mesh=Rectangle(width=75, height=0.5), rotation=0, restitution=0, color=(77, 63, 56)), partial(getCurrentPaletteColor, 'floor')),


            # jump walls
            (WorldObject(mass=0, position=Position(22.5, 3.25), mesh=Rectangle(width=5, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(27, 16.5), mesh=Rectangle(width=1, height=27), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(30.5, 3.25), mesh=Rectangle(width=5, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(35, 16), mesh=Rectangle(width=1, height=26), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(38.5, 3.25), mesh=Rectangle(width=5, height=0.5), rotation=0, restitution=1, color=(139, 145, 80)), partial(getCurrentPaletteColor, 'jumps')),
            (WorldObject(mass=0, position=Position(43, 15.5), mesh=Rectangle(width=1, height=25), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),

            # box
            (WorldObject(mass=30, position=Position(50, 4.25), mesh=Rectangle(width=4, height=2.5), rotation=0, restitution=0, color=(136, 136, 221)), partial(getCurrentPaletteColor, 'heavy')),

            # finish
            (WorldObject(mass=0, position=Position(68.5, 20.9), mesh=Rectangle(width=7, height=33.2), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
            (WorldObject(mass=0, position=Position(74.5, 20.25), mesh=Rectangle(width=1, height=34.5), rotation=0, restitution=0.5, color=(189, 170, 151)), partial(getCurrentPaletteColor, 'walls')),
        ],

        (WorldObject(mass=0, position=Position(73, 3.5), mesh=Rectangle(width=1, height=1), rotation=0, restitution=0.5, color=(0, 255, 0)), lambda: (0, 255, 0)),
    ),
]

def getLevels():
    currentLevels: list[tuple[list[WorldObject], WorldObject]] = []
    for lvl in levels:
        lvlElements: list[WorldObject] = []
        for lvlObj in lvl[0]:
            color = lvlObj[1]()
            obj = lvlObj[0]
            lvlElements.append(WorldObject(mass=obj.mass, position=obj.position, mesh=obj.mesh, rotation=obj.rotation, restitution=obj.restitution, color=color))
        color = lvl[1][1]()
        obj = lvl[1][0]
        lvlFinish: WorldObject = WorldObject(mass=obj.mass, position=obj.position, mesh=obj.mesh, rotation=obj.rotation, restitution=obj.restitution, color=color)
        currentLevels.append((lvlElements, lvlFinish))
    return currentLevels
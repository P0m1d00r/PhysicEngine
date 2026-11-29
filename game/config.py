screen_width = 1920
screen_height = 1080
scale = screen_width / 48
MAP_WIDTH = 75
MAP_HEIGHT = 37.5
menuScaleMultiplier = 2

def getScreenWidth():
    return screen_width
def setScreenWidth(value: int):
    global screen_width
    global scale
    screen_width = value
    scale = value / 48
def getScreenHeight():
    return screen_height
def setScreenHeight(value: int):
    global screen_height
    screen_height = value

def getMenuScale():
    return menuScaleMultiplier * scale

def getScale():
    return scale

def getMapHeight():
    return MAP_HEIGHT * scale
def getMapWidth():
    return MAP_WIDTH * scale
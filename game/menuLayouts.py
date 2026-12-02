from .levels import getLevels
from .menuUtils import Button, Stat, LevelMiniature, screenMiddleX, screenMiddleY
from .config import getScreenWidth, getScreenHeight, getMenuScale, MAP_WIDTH, MAP_HEIGHT, getScale, getMenuScaleMultiplier
from functools import partial
from .levels import nextPalette, previousPalette

mainLayout: tuple[list[Button], list[Stat], list[LevelMiniature]] = ([], [], [])
settingsMenuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]] = ([], [], [])
gameMenuLayout: tuple[list[Button], list[Stat], list[LevelMiniature]] = ([], [], [])
gameSelectorLayout: tuple[list[Button], list[Stat], list[LevelMiniature]] = ([], [], [])
winScreenLayout: tuple[list[Button], list[Stat], list[LevelMiniature]] = ([], [], [])

def reloadLayouts():
    from .mainMenu import (startGameSelevtor, startGameSettings, leaveGame, getMenuScaleMultiplierStr, addMenuScaleMultiplier, subMenuScaleMultiplier, startGameSelectorLevel, addPlayerRed, addPlayerGreen, addPlayerBlue, subPlayerRed, subPlayerGreen, subPlayerBlue, getPlayerRedStr, getPlayerGreenStr, getPlayerBlueStr, getCurrentPaletteName)
    from .gameMenu import (closeMenu, restartGame, openMainMenu, getMass, getRestitution, getPlayerMesh, addPlayerMass, subPlayerMass, addPlayerRestitution, subPlayerRestitution, switchPlayerMesh)
    from .winScreen import (closeWinScreen)
    global mainLayout, settingsMenuLayout, gameMenuLayout, gameSelectorLayout, winScreenLayout
    mainLayout = (
            [
                Button('Start Game', screenMiddleX(8), screenMiddleY(1) + 2, 8, 1, startGameSelevtor),
                Button('Settings', screenMiddleX(8), screenMiddleY(1) + 4, 8, 1, startGameSettings),
                Button('Quit', screenMiddleX(8), screenMiddleY(1) + 6, 8, 1, leaveGame),
            ],
            [],
            []
        )

    settingsMenuLayout = (
            [],
            [
                Stat('Menu Scale', getMenuScaleMultiplierStr, screenMiddleX(3), screenMiddleY(1), addMenuScaleMultiplier, subMenuScaleMultiplier),
                Stat('Palette', getCurrentPaletteName, screenMiddleX(3) - 5, screenMiddleY(1), nextPalette, previousPalette),
                Stat('Red', getPlayerRedStr, screenMiddleX(3) - 5, screenMiddleY(1) - 4.5, addPlayerRed, subPlayerRed),
                Stat('Green', getPlayerGreenStr, screenMiddleX(3), screenMiddleY(1) - 4.5, addPlayerGreen, subPlayerGreen),
                Stat('Blue', getPlayerBlueStr, screenMiddleX(3) + 5, screenMiddleY(1) - 4.5, addPlayerBlue, subPlayerBlue)
            ],
            []
        )

    gameMenuLayout = (
            [
                Button('Continue', screenMiddleX(8), screenMiddleY(1) + 1, 8, 1, closeMenu),
                Button('Restart', screenMiddleX(8), screenMiddleY(1) + 3, 8, 1, restartGame),
                Button('Quit', screenMiddleX(8), screenMiddleY(1) + 5, 8, 1, openMainMenu)
            ],
            [
                Stat('Mass', getMass, screenMiddleX(3) - 5, screenMiddleY(1) - 4, addPlayerMass, subPlayerMass),
                Stat('Restitution', getRestitution, screenMiddleX(3), screenMiddleY(1) - 4, addPlayerRestitution, subPlayerRestitution),
                Stat('Mesh', getPlayerMesh, screenMiddleX(3) + 5, screenMiddleY(1) - 4, switchPlayerMesh, switchPlayerMesh),
            ],
            []
        )

    gameSelectorLayout = ([], [], [])

    winScreenLayout = (
        [Button('Continue', screenMiddleX(8), screenMiddleY(1) + 3, 8, 1, closeWinScreen)],
        [],
        []
    )

    offset = 5
    levels = getLevels()
    for i in range(len(levels)):
        x = screenMiddleX(9) + (-offset if i % 2 == 0 else offset)
        y = screenMiddleY(9 * MAP_HEIGHT / MAP_WIDTH) - 3 + (i // 2) * 6
        gameSelectorLayout[2].append(LevelMiniature(x, y, 9, levels[i], partial(startGameSelectorLevel, i)))

def getMainLayout() -> tuple[list[Button], list[Stat], list[LevelMiniature]]:
    return mainLayout
def getSettingsMenuLayout() -> tuple[list[Button], list[Stat], list[LevelMiniature]]:
    return settingsMenuLayout
def getGameMenuLayout() -> tuple[list[Button], list[Stat], list[LevelMiniature]]:
    return gameMenuLayout
def getGameSelectorLayout() -> tuple[list[Button], list[Stat], list[LevelMiniature]]:
    return gameSelectorLayout
def getWinScreenLayout() -> tuple[list[Button], list[Stat], list[LevelMiniature]]:
    return winScreenLayout

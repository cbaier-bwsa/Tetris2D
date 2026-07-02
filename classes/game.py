import arcade.color
from arcade.types import Color

from classes.blocks import Block


class Game:
    """
    Datenstruktur für die Oberfläche
    Raster für Rand und Steine
    """
    def __init__(self, width : int = 10, height : int = 20):
        self.width : int = width + 2
        self.height : int = height + 2
        self.grid : list[list[ Color | None ]] = []
        self.block = Block.random_block()
        self.init_block_position()

        for index in range(0, self.height):
            self.grid.append( [None] * self.width )
            self.grid[index][0] = arcade.color.DARK_GRAY
            self.grid[index][self.width-1] = arcade.color.DARK_GRAY

        for index in range(1, self.width-1):
            self.grid[self.height-1][index] = arcade.color.DARK_GRAY

    def init_block_position(self):
        if self.block is not None:
            block_height = len(self.block.shape)
            block_width = len(self.block.shape[0])
            self.block.x = 5
            self.block.y = 0
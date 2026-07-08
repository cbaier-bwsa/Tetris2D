from __future__ import annotations

import math
from enum import Enum

import arcade
from arcade.types import Color

from classes.blocks import Block


class Game:
    """
    Datenstruktur für die Oberfläche
    Raster für Rand und Steine
    """

    class Movement(Enum):
        MOVE_LEFT = (-1, 0)
        MOVE_RIGHT = (1, 0)
        MOVE_DOWN = (0, 1)
        ROTATION = (0, 0)

    def __init__(self, width : int = 10, height : int = 20):
        self.width : int = width + 2
        self.height : int = height + 2
        self.grid : list[list[ Color | None ]] = []
        self.block : Block | None = None
        self.game_over : bool = False
        self.init_new_game()

    def init_block_position(self) -> bool:
        if self.block is not None and self.block.shape:
            block_height : int = len(self.block.shape)
            block_width : int = len(self.block.shape[0])
            self.block.x = 1 + math.ceil( (self.width - 2 - block_width) / 2 )
            self.block.y = 0

            for dy in range(0, block_height):
                for dx in range(0, block_width):
                    if self.block.shape[dy][dx] and self.grid[self.block.y+dy][self.block.x+dx] is not None:
                        return False
            return True
        return False

    def init_new_game(self):
        self.grid = []
        self.block = None
        self.game_over = False

        for index in range(0, self.height):
            self.grid.append( [None] * self.width )
            self.grid[index][0] = arcade.color.DARK_GRAY
            self.grid[index][self.width-1] = arcade.color.DARK_GRAY

        for index in range(1, self.width-1):
            self.grid[self.height-1][index] = arcade.color.DARK_GRAY

    def check_movement(self, movement : Game.Movement) -> bool:
        if self.block is not None:
            if movement in [Game.Movement.MOVE_LEFT, Game.Movement.MOVE_RIGHT, Game.Movement.MOVE_DOWN]:

                move_x, move_y = movement.value

                for dy in range(0, len(self.block.shape)):
                    for dx in range(0, len(self.block.shape[dy])):
                        if self.block.shape[dy][dx] is True and self.grid[self.block.y+dy+move_y][self.block.x+dx+move_x] is not None:
                            return False

                return True

        return False

    def move(self, movement : Game.Movement):
        if self.block:
            move_x, move_y = movement.value
            self.block.x += move_x
            self.block.y += move_y

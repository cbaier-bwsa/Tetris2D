from __future__ import annotations
import random

import arcade
from arcade.types import Color

class Block:
    SHAPES: list[Block] = []

    def __init__(self,
                     shapes : list[list[list[bool]]],
                     color : Color
                 ):
        self.x : int = 0
        self.y : int = 0
        self.shapes : list[list[list[bool]]] = shapes
        self.rotation = 0
        self.shape : list[list[bool]] = shapes[self.rotation]
        self.color : Color = color

    def set_position(self, x : int, y : int):
        self.x = x
        self.y = y

    def rotate(self):
        self.rotation = ( self.rotation + 1 ) % len(self.shapes)
        self.shape = self.shapes[self.rotation]

    @staticmethod
    def random_block() -> Block | None:
        return Block.SHAPES[random.randrange(len(Block.SHAPES))] if len(Block.SHAPES) > 0 else None



Block.SHAPES = [
    Block([
        [[True, True],[True, True]]
    ], arcade.color.YELLOW),
    Block([
        [[True, True, True, True]],
        [[True],[True],[True],[True]]
    ], arcade.color.LIGHT_SKY_BLUE),

    #Block([[False, True, False],[True, True, True]], arcade.color.PURPLE),
    #Block([[False, True, True],[True, True, False]], arcade.color.ARCADE_GREEN),
    #Block([[True, False, False],[True, True, True]], arcade.color.ORANGE),
    #Block([[False, False, True],[True, True, True]], arcade.color.BLUE),
    #Block([[True, True, False],[False, True, True]], arcade.color.RED)
]
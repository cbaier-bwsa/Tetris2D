import arcade
import random
from arcade.types import Color

class Block:
    SHAPES = []

    def __init__(self,
                     shape : list[list[bool]] | None = None,
                     color : Color | None = None
                 ):
        self.x = None
        self.y = None
        self.shape = shape
        self.color = color

    def is_valid(self):
        return self.shape is not None and self.color is not None

    def set_shape(self, shape):
        self.shape = shape

    def set_color(self, color):
        self.color = color

    def set_position(self, x : int, y : int):
        self.x = x
        self.y = y

    @staticmethod
    def random_block():
        return Block.SHAPES[random.randrange(len(Block.SHAPES))] if len(Block.SHAPES) > 0 else None



Block.SHAPES = [
    Block([[True, True],[True, True]], arcade.color.YELLOW)
]
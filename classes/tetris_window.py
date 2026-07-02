import arcade
from classes.game import Game
from classes.blocks import Block
from arcade.types import Color

class TetrisWindow(arcade.Window):
    SIZE_PER_PIXEL = 20
    OFFSET_LEFT = 20
    OFFSET_RIGHT = 20
    OFFSET_TOP = 20
    OFFSET_BOTTOM = 20

    def __init__(self):

        self.game : Game = Game()

        window_width : int = self.game.width * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_LEFT + TetrisWindow.OFFSET_RIGHT
        window_height : int = self.game.height * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_TOP + TetrisWindow.OFFSET_BOTTOM

        super().__init__(window_width, window_height, "Tetris")
        arcade.set_background_color(arcade.color.LIGHT_GRAY)
        self.set_update_rate(1 / 2)
        self.on_draw()
        self.draw(0)

        self.val = 0

    def on_draw(self):
        self.clear()
        arcade.draw_rect_filled(arcade.LBWH(TetrisWindow.OFFSET_LEFT, TetrisWindow.OFFSET_BOTTOM, self.game.width * TetrisWindow.SIZE_PER_PIXEL, self.game.height * TetrisWindow.SIZE_PER_PIXEL), arcade.color.BLACK)
        for y in range(0, len(self.game.grid)):
            for x in range(0, len(self.game.grid[y])):
                if self.game.grid[y][x] is not None:
                    x0 = x * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_LEFT
                    y0 = self.game.height * TetrisWindow.SIZE_PER_PIXEL - (
                                y + 1) * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_BOTTOM
                    # print(x,y,"=>",x0,y0)

                    color_background = self.game.grid[y][x]
                    color_border = Color(max(0, color_background.r - 64), max(0, color_background.g - 64),
                                         max(0, color_background.b - 64))
                    arcade.draw_rect_filled(
                        arcade.LBWH(x0, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL), color_background)
                    arcade.draw_rect_outline(
                        arcade.LBWH(x0 + 1, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL - 1),
                        color_border)

        if self.game.block is not None:
            for y in range(0, len(self.game.block.shape)):
                for x in range(0, len(self.game.block.shape[y])):
                    if self.game.block.shape[y][x]:
                        x0 = ( self.game.block.x + x ) * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_LEFT
                        y0 = self.game.height * TetrisWindow.SIZE_PER_PIXEL - (
                                    ( self.game.block.y + y ) + 1) * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_BOTTOM

                        color_background = self.game.block.color
                        color_border = Color(max(0, color_background.r - 64), max(0, color_background.g - 64),
                                             max(0, color_background.b - 64))
                        arcade.draw_rect_filled(arcade.LBWH(x0, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL),
                                                color_background)
                        arcade.draw_rect_outline(
                            arcade.LBWH(x0 + 1, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL - 1), color_border)

    def on_update(self, delta_time):
        if self.game.block is not None:
            if self.game.block.y < self.game.height - 5:
                self.game.block.y += 1
            else:
                self.game.block = Block.random_block()
                self.game.init_block_position()

